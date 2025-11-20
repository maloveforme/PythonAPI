import tkinter as tk
import tkinter.messagebox
import serial.tools.list_ports
import sys
import os

class Common:
    """
    공통 유틸리티 클래스
    - 현재 실행 중인 작업 디렉터리 반환
    - 메시지 알림창
    - CAN 전용 포트 반환
    - 현재 경로 반환
    """

    @staticmethod
    def output_notification(type, message):
        """
        - 메시지 알림창 출력 (Tkinter 기반)
        - 예시(1) `CommonClass.output_notification("Error", "파일이 없습니다.")`
        - 예시(2) `CommonClass.output_notification("Complete", "성공")`
        """
        temp_root = tk.Tk()
        temp_root.withdraw()
        temp_root.attributes("-topmost", True)

        if type == "Error":
            tkinter.messagebox.showerror(title="Error", message=message)
        elif type == "Complete":
            tkinter.messagebox.showinfo(title="Complete", message=message)
        temp_root.destroy()

    @staticmethod
    def find_serial_port(interface, channel=1):
        """
        - slcan: USB 직렬 장치(Serial Port) 중 "USB 직렬 장치"라는 이름이 포함된 포트 자동 검색 후 반환
            - 예시: CommonClass.find_serial_port("slcan")
            - 반환: 포트 `"COM3"`
        - pcan: 연결된 버스의 채널을 자동으로 선택후 반환
            - 예시: CommonClass.find_serial_port("pcan", 1)
            - 반환: PCAN 포트 `"PCAN_USBBUS1"`
        """
        if interface == "slcan":
            ports = serial.tools.list_ports.comports()
            for port in ports:
                if "USB 직렬 장치" in port.description:
                    return port.device
            return None
        elif (interface == "pcan") and (1 <= channel <= 2):
            return f"PCAN_USBBUS{channel}"
        else:
            return None
    
    @staticmethod
    def get_base_path():
        r"""
        - 실행 파일 기준 경로 반환
        - 예시: CommonClass.get_base_path() 
        - 반환: 경로 `d:\AJIN\1.Work\0.PTC\2.Program\CAN\CustomLibrary`
        """
        if hasattr(sys, '_MEIPASS'):
            return os.path.dirname(os.path.abspath(sys.executable))
        else:
            return os.path.dirname(os.path.abspath(__file__))
