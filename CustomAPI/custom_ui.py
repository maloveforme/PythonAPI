import ctypes

class UI:
    """
    공통 UI 유틸리티 클래스
    - 디스플레이 DPI 배율 계산
    - 화면 해상도(가로, 세로) 픽셀 단위
    """    

    @staticmethod
    def get_display_ratio():
        """
        - 현재 디스플레이의 DPI 배율 (Scaling factor) 계산
        - 예시: CommonUIClass.get_display_ratio() 
        - 반환: 배율 `1.25`
        """
        user32 = ctypes.windll.user32
        gdi32 = ctypes.windll.gdi32
        ctypes.windll.shcore.SetProcessDpiAwareness(2)

        hdc = user32.GetDC(0)
        dpi_x = gdi32.GetDeviceCaps(hdc, 88)
        user32.ReleaseDC(0, hdc)

        scaling_factor = dpi_x / 96.0
        return scaling_factor

    @staticmethod
    def get_screen_resolution():
        """
        - 화면 해상도 (가로, 세로) 픽셀 단위 반환
        - 예시: CommonUIClass.get_screen_resolution() 
        - 반환: 해상도 `1920,1080`
        """
        user32 = ctypes.windll.user32
        user32.SetProcessDPIAware()
        screen_width = user32.GetSystemMetrics(0)
        screen_height = user32.GetSystemMetrics(1)

        return screen_width,screen_height    

    @staticmethod
    def rgb_to_hex(r, g, b):
        """
        - RGB 값을 HEX 코드로 변환
        - 예시: CommonUIClass.rgb_to_hex(255, 0, 0) // `#ff0000`
        """
        return f'#{r:02x}{g:02x}{b:02x}'