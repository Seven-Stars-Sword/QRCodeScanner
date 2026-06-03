import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageGrab
from pyzbar.pyzbar import decode
import webbrowser

def is_safe_url(url):
    # 检查URL是否使用安全协议
    safe_protocols = ['http://', 'https://']
    has_safe_protocol = any(url.lower().startswith(protocol) for protocol in safe_protocols)
    
    # 检查是否包含可疑关键词
    suspicious_keywords = ['malware', 'virus', 'hack', 'phishing', 'scam']
    has_suspicious_words = any(keyword in url.lower() for keyword in suspicious_keywords)
    
    return has_safe_protocol and not has_suspicious_words

def scan_qr_code():
    try:
        # 截取屏幕
        screenshot = ImageGrab.grab()
        # 解码二维码
        decoded_objects = decode(screenshot)

        if decoded_objects:
            # 收集所有二维码数据
            qr_data_list = []
            unsafe_urls = []  # 存储不安全的链接

            for obj in decoded_objects:
                data = obj.data.decode('utf-8')

                # 检查链接安全性
                if not is_safe_url(data):
                    unsafe_urls.append(data)
                else:
                    qr_data_list.append(data)

            # 显示不安全链接警告
            if unsafe_urls:
                unsafe_msg = "\n".join([f"- {url}" for url in unsafe_urls])
                messagebox.showwarning("警告", f"检测到以下不安全的链接:\n{unsafe_msg}\n已过滤，不提供打开选项！")

            # 如果有安全链接，提供选择界面
            if qr_data_list:
                # 创建选择对话框
                selection_window = tk.Toplevel(root)
                selection_window.title("选择要打开的链接")
                selection_window.geometry("400x300")

                tk.Label(selection_window, text="请选择要打开的链接:", font=("Arial", 12)).pack(pady=10)

                # 创建滚动列表
                frame = tk.Frame(selection_window)
                frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

                canvas = tk.Canvas(frame)
                scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
                scrollable_frame = tk.Frame(canvas)

                scrollable_frame.bind(
                    "<Configure>",
                    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                )

                canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                canvas.configure(yscrollcommand=scrollbar.set)

                # 添加链接按钮
                for i, url in enumerate(qr_data_list):
                    # 创建水平框架容器
                    link_frame = tk.Frame(scrollable_frame)
                    link_frame.pack(pady=2, fill=tk.X)

                    # 创建链接标签
                    url_label = tk.Label(
                        link_frame,
                        text=f"{i + 1}. {url[:60]}{'...' if len(url) > 60 else ''}",
                        wraplength=300,
                        justify=tk.LEFT,
                        anchor="w"
                    )
                    url_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

                    # 创建"浏览"按钮
                    browse_btn = tk.Button(
                        link_frame,
                        text="浏览",
                        command=lambda u=url: open_url_and_notify(u),
                        width=8,
                        relief="flat",  # 去除默认边框
                        bg="#4A90E2",  # 设置背景色
                        fg="white",  # 设置文字颜色
                        activebackground="#357ABD",  # 设置按下时的背景色
                        activeforeground="white",  # 设置按下时的文字颜色
                        bd=0,  # 边框宽度为0
                        highlightthickness=0  # 去除焦点高亮线
                    )
                    browse_btn.pack(side=tk.RIGHT)

                canvas.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")

                # 关闭按钮
                close_btn = tk.Button(selection_window, text="关闭", command=selection_window.destroy)
                close_btn.pack(pady=10)
            else:
                messagebox.showinfo("提示", "没有找到安全的链接可供打开")
        else:
            messagebox.showwarning("未找到", "屏幕上没有找到二维码")
    except Exception as e:
        messagebox.showerror("错误", f"发生错误: {e}")

def open_url_and_notify(url):
    """打开URL并在新窗口中显示结果，5秒后自动关闭"""
    try:
        webbrowser.open(url)
        result_window = tk.Toplevel(root)
        result_window.title("操作结果")
        # 计算窗口大小，考虑两个标签的显示
        url_lines = url.split('\n') if '\n' in url else [url]
        max_line_length = max(len(line) for line in url_lines)
        num_lines = len(url_lines) + (max_line_length // 50)  # 每50个字符增加一行

        # 设置窗口尺寸，为倒计时标签预留空间
        window_width = min(500, max(300, max_line_length * 6 + 40))  # 字符宽度约6像素 + 边距
        window_height = min(300, max(120, 100 + num_lines * 20))  # 每行约20像素高度 + 倒计时标签空间

        result_window.geometry(f"{window_width}x{window_height}")

        # 设置窗口始终在最前面
        result_window.attributes('-topmost', True)

        # 创建显示文本和倒计时的标签
        message_text = f"已打开链接:\n{url}"
        label = tk.Label(
            result_window,
            text=message_text,
            font=("SimSun", 10),
            wraplength=window_width - 40  # 根据窗口宽度设置自动换行，留出边距
        )
        label.pack(pady=(10, 5))  # 上下间距

        # 倒计时标签 - 确保有足够的空间显示
        countdown_label = tk.Label(
            result_window,
            text="",
            font=("SimSun", 9),
            fg="gray"
        )
        countdown_label.pack(pady=(0, 10))

        # 倒计时关闭
        def countdown(count):
            if count > 0:
                countdown_label.config(text=f"窗口将在 {count} 秒后关闭...")
                result_window.after(1000, countdown, count-1)
            else:
                result_window.destroy()

        countdown(5)  # 开始5秒倒计时

    except Exception as e:
        messagebox.showerror("错误", f"无法打开链接: {e}")

# 创建主窗口
root = tk.Tk()
root.title("二维码扫描器")
# 获取图标文件的绝对路径
icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icon.png')
root.iconphoto(True, tk.PhotoImage(file=icon_path))

root.geometry("200x100")
# 禁止窗口最大化和调整大小
root.resizable(False, False)

# 创建按钮
scan_button = tk.Button(root, text="扫描二维码", command=scan_qr_code)
scan_button.pack(pady=20)

# 运行主循环
root.mainloop()

# 生成exe
# pyinstaller --onedir --windowed --name="QR Code Assistant" --icon=icon.png --hidden-import=PIL --hidden-import=pyzbar.pyzbar --collect-binaries=pyzbar --add-data "icon.png;." QR.py
# pyinstaller --onefile --windowed --name="QR Code Assistant" --icon=icon.png --hidden-import=PIL --hidden-import=pyzbar.pyzbar --collect-binaries=pyzbar --add-data "icon.png;." QR.py -F