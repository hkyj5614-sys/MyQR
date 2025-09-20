#!/usr/bin/env python3
"""
완전한 QR 코드 생성기 GUI
모든 필수 기능을 포함한 사용자 친화적인 인터페이스
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import os
import pyperclip
import io
from qr_generator import QRGenerator


class CompleteQRGeneratorGUI:
    """완전한 QR 코드 생성기 GUI 클래스"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("QR 코드 생성기 - 완전판")
        self.root.geometry("800x950")
        self.root.resizable(True, True)
        
        # QR 생성기 인스턴스 (중앙 이미지 적당한 크기로 설정)
        self.qr_generator = QRGenerator(box_size=30, center_image_ratio=4)
        
        # 변수들
        self.url_var = tk.StringVar()
        self.image_path_var = tk.StringVar()
        self.qr_size_var = tk.IntVar(value=30)  # QR 코드 크기 변수
        self.current_qr_file = None
        
        # GUI 구성
        self.setup_ui()
        
    def setup_ui(self):
        """UI 구성"""
        # 메인 컨테이너
        main_container = ttk.Frame(self.root, padding="20")
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 그리드 가중치 설정
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(4, weight=1)  # 미리보기 영역이 확장되도록
        
        # 타이틀
        title_label = ttk.Label(main_container, text="🔗 QR 코드 생성기", 
                               font=('Arial', 20, 'bold'))
        title_label.grid(row=0, column=0, pady=(0, 25))
        
        # 1. URL 입력 섹션
        self.create_url_section(main_container, row=1)
        
        # 2. 이미지 업로드 섹션
        self.create_image_section(main_container, row=2)
        
        # 3. 생성 버튼
        self.create_generate_section(main_container, row=3)
        
        # 4. 미리보기 및 액션 섹션
        self.create_preview_section(main_container, row=4)
        
        # 상태 바
        self.create_status_bar()
        
    def create_url_section(self, parent, row):
        """URL 입력 섹션"""
        url_frame = ttk.LabelFrame(parent, text="🌐 URL 입력", padding="15")
        url_frame.grid(row=row, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        url_frame.columnconfigure(0, weight=1)
        
        # URL 입력 필드
        self.url_entry = ttk.Entry(url_frame, textvariable=self.url_var, 
                                  font=('Arial', 12), width=60)
        self.url_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # 예시 버튼들
        example_frame = ttk.Frame(url_frame)
        example_frame.grid(row=1, column=0, sticky=tk.W)
        
        ttk.Button(example_frame, text="구글 예시", 
                  command=lambda: self.url_var.set("https://www.google.com")).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(example_frame, text="네이버 예시", 
                  command=lambda: self.url_var.set("https://www.naver.com")).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(example_frame, text="🗑️ 지우기", 
                  command=lambda: self.url_var.set("")).pack(side=tk.LEFT)
        
    def create_image_section(self, parent, row):
        """이미지 업로드 섹션"""
        image_frame = ttk.LabelFrame(parent, text="🖼️ 로고/이미지 업로드 (선택사항)", padding="15")
        image_frame.grid(row=row, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        image_frame.columnconfigure(0, weight=1)
        
        # 이미지 드롭 존
        self.drop_frame = tk.Frame(image_frame, bg="lightgray", relief="ridge", bd=2, height=80)
        self.drop_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        self.drop_frame.grid_propagate(False)  # 크기 고정
        
        # 드롭 존 라벨
        self.drop_label = tk.Label(self.drop_frame, text="클릭하여 이미지 선택", 
                                  bg="lightgray", fg="gray", font=('Arial', 11))
        self.drop_label.place(relx=0.5, rely=0.5, anchor="center")
        
        # 드롭 존 클릭 이벤트
        self.drop_frame.bind("<Button-1>", self.on_drop_click)
        self.drop_label.bind("<Button-1>", self.on_drop_click)
        
        # 버튼들
        button_frame = ttk.Frame(image_frame)
        button_frame.grid(row=1, column=0, sticky=tk.W)
        
        ttk.Button(button_frame, text="📁 이미지 업로드", 
                  command=self.upload_image).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="🗑️ 이미지 제거", 
                  command=self.remove_image).pack(side=tk.LEFT)
        
    def create_generate_section(self, parent, row):
        """QR 코드 생성 섹션"""
        generate_frame = ttk.Frame(parent)
        generate_frame.grid(row=row, column=0, pady=20)
        
        self.generate_btn = ttk.Button(generate_frame, text="🚀 QR 코드 생성", 
                                      command=self.generate_qr, 
                                      style='Accent.TButton')
        self.generate_btn.pack()
        
    def create_preview_section(self, parent, row):
        """미리보기 및 액션 섹션"""
        preview_frame = ttk.LabelFrame(parent, text="👁️ 미리보기 & 액션", padding="15")
        preview_frame.grid(row=row, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)
        
        # 미리보기 영역
        self.preview_label = ttk.Label(preview_frame, text="QR 코드를 생성하면 여기에 미리보기가 표시됩니다.", 
                                      foreground="gray", font=('Arial', 12), anchor="center")
        self.preview_label.grid(row=0, column=0, pady=10, padx=10)
        
        # 액션 버튼들
        action_frame = ttk.Frame(preview_frame)
        action_frame.grid(row=1, column=0, pady=(10, 0))
        
        self.copy_btn = ttk.Button(action_frame, text="📋 QR 클립보드 복사", 
                                  command=self.copy_qr_to_clipboard, state="disabled")
        self.copy_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.save_btn = ttk.Button(action_frame, text="💾 PNG 저장", 
                                  command=self.save_qr, state="disabled")
        self.save_btn.pack(side=tk.LEFT)
        
    def create_status_bar(self):
        """상태 바"""
        self.status_var = tk.StringVar(value="준비됨")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, 
                              relief=tk.SUNKEN, padding="5")
        status_bar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
    def on_drop_click(self, event):
        """드롭 존 클릭 이벤트"""
        self.upload_image()
        
    def upload_image(self):
        """이미지 업로드"""
        filetypes = [
            ("이미지 파일", "*.png *.jpg *.jpeg *.gif *.bmp *.webp"),
            ("모든 파일", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title="로고/이미지 선택",
            filetypes=filetypes
        )
        
        if filename:
            self.image_path_var.set(filename)
            self.update_image_preview(filename)
            
    def update_image_preview(self, image_path):
        """이미지 미리보기 업데이트"""
        try:
            # 기존 미리보기 제거
            for widget in self.drop_frame.winfo_children():
                if isinstance(widget, tk.Label) and widget != self.drop_label:
                    widget.destroy()
            
            # 이미지 로드 및 리사이즈
            img = Image.open(image_path)
            img.thumbnail((60, 60), Image.Resampling.LANCZOS)
            
            # tkinter용 이미지로 변환
            self.preview_image = ImageTk.PhotoImage(img)
            
            # 드롭 존에 이미지 표시
            image_label = tk.Label(self.drop_frame, image=self.preview_image, bg="lightgray")
            image_label.place(relx=0.5, rely=0.5, anchor="center")
            
            # 텍스트 라벨 숨기기
            self.drop_label.place_forget()
            
            # 파일명 표시
            filename = os.path.basename(image_path)
            self.status_var.set(f"이미지 업로드됨: {filename}")
            
        except Exception as e:
            messagebox.showerror("오류", f"이미지를 불러올 수 없습니다: {e}")
            
    def remove_image(self):
        """이미지 제거"""
        self.image_path_var.set("")
        
        # 미리보기 제거
        for widget in self.drop_frame.winfo_children():
            if isinstance(widget, tk.Label) and widget != self.drop_label:
                widget.destroy()
        
        # 텍스트 라벨 다시 표시
        self.drop_label.place(relx=0.5, rely=0.5, anchor="center")
        self.status_var.set("이미지가 제거되었습니다")
        
    def generate_qr(self):
        """QR 코드 생성"""
        # 입력 검증
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("오류", "URL을 입력해주세요.")
            self.url_entry.focus()
            return
            
        try:
            # 상태 업데이트
            self.status_var.set("QR 코드 생성 중...")
            self.root.update()
            
            # QR 코드 생성
            image_path = self.image_path_var.get().strip() if self.image_path_var.get().strip() else None
            
            # 사용자의 홈 디렉토리에 파일 저장 (읽기 전용 파일 시스템 문제 해결)
            import os
            home_dir = os.path.expanduser("~")
            output_file = os.path.join(home_dir, "Desktop", "generated_qr.png")
            
            self.current_qr_file = self.qr_generator.create_qr_with_image(
                data=url,
                center_image_path=image_path,
                output_path=output_file
            )
            
            # 미리보기 업데이트
            self.update_qr_preview(self.current_qr_file)
            
            # 버튼 활성화
            self.copy_btn.configure(state="normal")
            self.save_btn.configure(state="normal")
            
            # 성공 메시지
            self.status_var.set("QR 코드 생성 완료!")
            
        except Exception as e:
            self.status_var.set("생성 실패")
            messagebox.showerror("오류", f"QR 코드 생성 중 오류가 발생했습니다:\n{str(e)}")
            
    def update_qr_preview(self, qr_file_path):
        """QR 코드 미리보기 업데이트"""
        try:
            # 이미지 로드 및 리사이즈
            img = Image.open(qr_file_path)
            # 미리보기 크기를 더 작게 조정 (전체가 보이도록)
            img.thumbnail((300, 300), Image.Resampling.LANCZOS)
            
            # tkinter용 이미지로 변환
            self.qr_preview_image = ImageTk.PhotoImage(img)
            
            # 미리보기 레이블 업데이트
            self.preview_label.configure(image=self.qr_preview_image, text="")
            
        except Exception as e:
            print(f"QR 코드 미리보기 업데이트 오류: {e}")
            
    def copy_qr_to_clipboard(self):
        """QR 코드 이미지를 클립보드로 복사"""
        if not self.current_qr_file:
            messagebox.showwarning("경고", "복사할 QR 코드가 없습니다.")
            return
            
        try:
            # QR 코드 이미지를 클립보드로 복사 (macOS 전용)
            import subprocess
            subprocess.run(['osascript', '-e', f'''
                set the clipboard to (read (POSIX file "{os.path.abspath(self.current_qr_file)}") as «class PNGf»)
            '''])
            
            self.status_var.set("QR 코드가 클립보드에 복사되었습니다!")
            messagebox.showinfo("복사 완료", "QR 코드 이미지가 클립보드에 복사되었습니다!\n다른 앱에 붙여넣기할 수 있습니다.")
            
        except Exception as e:
            # macOS AppleScript가 실패한 경우 대안 방법
            try:
                # PIL 이미지를 사용한 대안 방법
                from PIL import ImageGrab
                img = Image.open(self.current_qr_file)
                
                # 임시로 이미지를 시스템 클립보드로 복사하는 다른 방법 시도
                output = io.BytesIO()
                img.save(output, format='PNG')
                output.seek(0)
                
                # 파일 경로만 클립보드에 복사 (백업 방법)
                pyperclip.copy(os.path.abspath(self.current_qr_file))
                self.status_var.set("QR 코드 파일 경로가 클립보드에 복사되었습니다!")
                messagebox.showinfo("복사 완료", "QR 코드 파일 경로가 클립보드에 복사되었습니다!")
                
            except Exception as e2:
                messagebox.showerror("오류", f"클립보드 복사 실패: {e2}")
            
    def save_qr(self):
        """QR 코드 PNG 저장"""
        if not self.current_qr_file:
            messagebox.showwarning("경고", "저장할 QR 코드가 없습니다.")
            return
            
        filename = filedialog.asksaveasfilename(
            title="QR 코드 저장",
            defaultextension=".png",
            filetypes=[("PNG 파일", "*.png"), ("모든 파일", "*.*")]
        )
        
        if filename:
            try:
                # 현재 QR 파일을 선택한 위치로 복사
                img = Image.open(self.current_qr_file)
                img.save(filename)
                self.status_var.set(f"QR 코드 저장 완료: {os.path.basename(filename)}")
                messagebox.showinfo("저장 완료", f"QR 코드가 저장되었습니다!\n{filename}")
            except Exception as e:
                messagebox.showerror("오류", f"저장 실패: {e}")


def main():
    """메인 함수"""
    root = tk.Tk()
    app = CompleteQRGeneratorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
