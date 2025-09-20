# QR 코드 생성기 🎯

중앙에 이미지를 넣을 수 있는 QR 코드 생성 파이썬 애플리케이션입니다.

![QR Generator Demo](https://img.shields.io/badge/Python-3.13-blue.svg)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ 주요 기능

### 🖼️ **이미지 중앙 삽입**
- 로고나 이미지를 QR 코드 중앙에 삽입
- 드래그 앤 드롭으로 간편한 이미지 업로드
- 이미지 미리보기 및 제거 기능

### 🔗 **URL 입력**
- 웹사이트 주소 입력
- 실시간 QR 코드 생성

### 👁️ **미리보기**
- 생성된 QR 코드 실시간 미리보기
- 창 크기에 최적화된 표시
- 고품질 이미지 렌더링

### 📋 **클립보드 복사**
- QR 코드 이미지를 클립보드에 직접 복사
- macOS 네이티브 지원

### 💾 **PNG 저장**
- 고해상도 PNG 파일로 저장
- 데스크톱에 자동 저장

## 🚀 설치 및 실행

### 필요 조건
- Python 3.8 이상
- macOS (권장)

### 의존성 설치
```bash
pip install -r requirements.txt
```

### 실행 방법

#### 1. Python 스크립트로 실행
```bash
python3 qr_gui_complete.py
```

#### 2. 실행파일로 실행 (macOS)
```bash
# 앱 빌드
pyinstaller --onedir --windowed --name "QR코드생성기" qr_gui_complete.py

# 앱 실행
open "dist/QR코드생성기.app"
```

## 📁 프로젝트 구조

```
MyQR/
├── qr_gui_complete.py      # 메인 GUI 애플리케이션
├── qr_generator.py         # QR 코드 생성 로직
├── requirements.txt        # Python 의존성
├── README.md              # 프로젝트 설명
└── .gitignore            # Git 무시 파일
```

## 🛠️ 기술 스택

- **GUI**: Tkinter (Python 표준 라이브러리)
- **이미지 처리**: Pillow (PIL)
- **QR 코드 생성**: qrcode
- **클립보드**: pyperclip
- **패키징**: PyInstaller

## 📱 사용법

1. **URL 입력**: 웹사이트 주소를 입력하세요
2. **이미지 선택** (선택사항): 
   - "이미지 선택" 버튼 클릭 또는
   - 드래그 앤 드롭으로 이미지 업로드
3. **QR 생성**: "QR 코드 생성" 버튼 클릭
4. **미리보기**: 생성된 QR 코드 확인
5. **복사/저장**: 
   - 클립보드 복사 또는
   - PNG 파일로 저장

## 🎨 스크린샷

### 메인 인터페이스
- 깔끔한 GUI 디자인
- 직관적인 사용자 인터페이스
- 실시간 미리보기

### QR 코드 품질
- 높은 오류 정정 레벨 (ERROR_CORRECT_H)
- 중앙 이미지 크기 최적화 (25%)
- 스마트폰으로 완벽한 스캔 가능

## 🔧 개발자 정보

### 빌드 명령어
```bash
# 개발 모드 실행
python3 qr_gui_complete.py

# macOS 앱 빌드
pyinstaller --onedir --windowed --name "QR코드생성기" qr_gui_complete.py

# 단일 실행파일 빌드
pyinstaller --onefile qr_gui_complete.py
```

### 커스터마이징
- `qr_generator.py`에서 QR 코드 설정 조정 가능
- `center_image_ratio`: 중앙 이미지 크기 비율 (기본값: 4)
- `box_size`: QR 코드 박스 크기 (기본값: 30)

## 📄 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능합니다.

## 🤝 기여하기

1. Fork 프로젝트
2. Feature 브랜치 생성 (`git checkout -b feature/AmazingFeature`)
3. 변경사항 커밋 (`git commit -m 'Add some AmazingFeature'`)
4. 브랜치에 Push (`git push origin feature/AmazingFeature`)
5. Pull Request 생성

---

**Made with ❤️ in Python**