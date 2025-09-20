#!/usr/bin/env python3
"""
QR 코드 생성기 - 중앙에 이미지를 배치한 QR 코드 생성 프로그램

사용법:
    python qr_generator.py
"""

import qrcode
from PIL import Image, ImageDraw
import os
import argparse
from typing import Optional


class QRGenerator:
    """이미지를 중앙에 배치한 QR 코드 생성 클래스"""
    
    def __init__(self, version: int = 1, box_size: int = 20, border: int = 4, center_image_ratio: int = 3):
        """
        QR 코드 생성기 초기화
        
        Args:
            version: QR 코드 버전 (1-40)
            box_size: 각 박스의 픽셀 크기
            border: 테두리 크기
            center_image_ratio: 중앙 이미지 크기 비율 (작을수록 큰 이미지)
        """
        self.version = version
        self.box_size = box_size
        self.border = border
        self.center_image_ratio = center_image_ratio
        
    def create_qr_with_image(self, data: str, center_image_path: Optional[str] = None, 
                           output_path: str = "qr_code.png") -> str:
        """
        이미지를 중앙에 배치한 QR 코드 생성
        
        Args:
            data: QR 코드에 인코딩할 데이터
            center_image_path: 중앙에 배치할 이미지 경로 (선택사항)
            output_path: 출력 파일 경로
            
        Returns:
            생성된 QR 코드 파일 경로
        """
        # QR 코드 생성
        qr = qrcode.QRCode(
            version=self.version,
            error_correction=qrcode.constants.ERROR_CORRECT_H,  # 높은 오류 정정 레벨
            box_size=self.box_size,
            border=self.border,
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        # QR 코드 이미지 생성
        qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
        
        # 중앙 이미지가 있는 경우 배치
        if center_image_path and os.path.exists(center_image_path):
            qr_img = self._add_center_image(qr_img, center_image_path)
        
        # 파일 저장
        qr_img.save(output_path)
        print(f"QR 코드가 성공적으로 생성되었습니다: {output_path}")
        
        return output_path
    
    def _add_center_image(self, qr_img: Image.Image, center_image_path: str) -> Image.Image:
        """
        QR 코드 중앙에 이미지 배치
        
        Args:
            qr_img: QR 코드 이미지
            center_image_path: 중앙에 배치할 이미지 경로
            
        Returns:
            중앙 이미지가 배치된 QR 코드 이미지
        """
        try:
            # 중앙 이미지 로드
            center_img = Image.open(center_image_path)
            
            # QR 코드 크기에 대한 중앙 이미지 크기 조정 (사용자 설정 비율 사용)
            qr_width, qr_height = qr_img.size
            center_size = min(qr_width, qr_height) // self.center_image_ratio
            
            # 중앙 이미지 리사이즈 (비율 유지)
            center_img.thumbnail((center_size, center_size), Image.Resampling.LANCZOS)
            
            # 원형 마스크 생성 (선택사항)
            center_img = self._make_circular_image(center_img)
            
            # 중앙 위치 계산
            center_x = (qr_width - center_img.width) // 2
            center_y = (qr_height - center_img.height) // 2
            
            # 중앙 이미지 배치
            qr_img.paste(center_img, (center_x, center_y), center_img if center_img.mode == 'RGBA' else None)
            
        except Exception as e:
            print(f"중앙 이미지 처리 중 오류 발생: {e}")
            print("중앙 이미지 없이 QR 코드를 생성합니다.")
        
        return qr_img
    
    def _make_circular_image(self, img: Image.Image) -> Image.Image:
        """
        이미지를 원형으로 만들기
        
        Args:
            img: 원본 이미지
            
        Returns:
            원형 이미지
        """
        # 정사각형으로 만들기
        size = min(img.size)
        img = img.resize((size, size), Image.Resampling.LANCZOS)
        
        # RGBA 모드로 변환
        img = img.convert('RGBA')
        
        # 원형 마스크 생성
        mask = Image.new('L', (size, size), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size, size), fill=255)
        
        # 마스크 적용
        output = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        output.paste(img, (0, 0))
        output.putalpha(mask)
        
        return output


def main():
    """메인 함수"""
    parser = argparse.ArgumentParser(description='이미지를 중앙에 배치한 QR 코드 생성기')
    parser.add_argument('--data', '-d', type=str, required=True, 
                       help='QR 코드에 인코딩할 데이터 (URL, 텍스트 등)')
    parser.add_argument('--image', '-i', type=str, 
                       help='중앙에 배치할 이미지 파일 경로')
    parser.add_argument('--output', '-o', type=str, default='qr_code_with_image.png',
                       help='출력 파일 경로 (기본값: qr_code_with_image.png)')
    parser.add_argument('--size', '-s', type=int, default=10,
                       help='QR 코드 박스 크기 (기본값: 10)')
    
    args = parser.parse_args()
    
    # QR 생성기 초기화
    qr_generator = QRGenerator(box_size=args.size)
    
    # QR 코드 생성
    output_file = qr_generator.create_qr_with_image(
        data=args.data,
        center_image_path=args.image,
        output_path=args.output
    )
    
    print(f"\n✅ QR 코드 생성 완료!")
    print(f"📄 데이터: {args.data}")
    if args.image:
        print(f"🖼️  중앙 이미지: {args.image}")
    print(f"💾 출력 파일: {output_file}")


def interactive_mode():
    """대화형 모드"""
    print("🔗 QR 코드 생성기에 오신 것을 환영합니다!")
    print("=" * 50)
    
    # 데이터 입력
    data = input("QR 코드에 넣을 데이터를 입력하세요 (URL, 텍스트 등): ").strip()
    if not data:
        print("❌ 데이터를 입력해주세요.")
        return
    
    # 이미지 파일 경로 입력
    image_path = input("중앙에 배치할 이미지 파일 경로를 입력하세요 (선택사항, Enter로 건너뛰기): ").strip()
    if image_path and not os.path.exists(image_path):
        print(f"⚠️  이미지 파일을 찾을 수 없습니다: {image_path}")
        image_path = None
    
    # 출력 파일명 입력
    output_path = input("출력 파일명을 입력하세요 (기본값: qr_code_with_image.png): ").strip()
    if not output_path:
        output_path = "qr_code_with_image.png"
    
    # QR 코드 생성
    qr_generator = QRGenerator()
    output_file = qr_generator.create_qr_with_image(
        data=data,
        center_image_path=image_path if image_path else None,
        output_path=output_path
    )
    
    print(f"\n✅ QR 코드 생성 완료!")
    print(f"📄 데이터: {data}")
    if image_path:
        print(f"🖼️  중앙 이미지: {image_path}")
    print(f"💾 출력 파일: {output_file}")


if __name__ == "__main__":
    import sys
    
    # 명령줄 인수가 있으면 CLI 모드, 없으면 대화형 모드
    if len(sys.argv) > 1:
        main()
    else:
        interactive_mode()
