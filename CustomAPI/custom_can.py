import can
from .custom_comm import Common

class CanHandler:
    """
    순수 CAN 라이브러리 클래스 (UI, 자동감지, 팝업 기능 없음)
    - Bus 초기화
    - Bus Close
    - 메시지 Send
    - 메시지 Receive
    - 주기 송신 ID 기반 관리
    """
    def __init__(self, interface: str, bitrate: int = 500000):
        """
        - interface: "slcan" 또는 "pcan"
        - channel:
            - slcan: "COM3" 같은 실제 포트명
            - pcan : "PCAN_USBBUS1" 같은 실제 채널명
        - bitrate: CAN bitrate
        """
        self.bus: can.BusABC | None = None
        self._interface = interface
        self._channel = Common.find_serial_port(interface)
        self._bitrate = bitrate
        self._timeout = 0

    def init(self) -> bool:
        """
        CAN Bus 초기화
        - 반환: 성공 `True` / 실패 `False`
        """
        try:
            self.bus = can.interface.Bus(
                channel=self._channel,
                interface=self._interface,
                bitrate=self._bitrate
            )
            return True
        
        except Exception as e:
            print(f"[CAN Init Error] {e}")
            return False

    def close(self) -> bool:
        """
        CAN Bus 종료 + 주기 송신 자동 종료
        - 반환: 성공 `True` / 실패 `False`
        """
        try:
            if self.bus is not None:
                self.bus.shutdown()
                self.bus = None
            return True

        except Exception as e:
            print(f"[CAN Close Error] {e}")
            return False

    def send(self, arb_id: int, data):
        """
        CAN 메시지 송신
        - arb_id : 0x123 형태의 정수 ID
        - data   : 최대 8바이트 (bytes/bytearray/list)
        - period : 주기 송신일 경우 ms 단위 (0이면 단발)

        반환:
        - 단발: 성공 `True` / 실패 `False`
        - 주기: 성공 `task 객체` / 실패 `None`
        """
        if self.bus is None:
            print("[CAN Error] Bus is not initialized")
            return False

        if not isinstance(data, (bytes, bytearray, list)) or len(data) > 8:
            raise ValueError("CAN data must be bytes/bytearray/list and <= 8 bytes.")

        try:
            msg = can.Message(
                arbitration_id=arb_id,
                data=data,
                is_extended_id=False,
                is_fd=False
            )
            self.bus.send(msg)
            return True

        except Exception as e:
            print(f"[CAN Send Error] {e}")
            return False 

    def recv(self):
        """
        CAN 수신 (timeout은 self.timeout 사용)
        - 반환: 성공 `can.Message` / 실패 `None`
        """
        if self.bus is None:
            print("[CAN Error] Bus is not initialized")
            return None

        try:
            return self.bus.recv(timeout=self._timeout)
        
        except Exception as e:
            print(f"[CAN Receive Error] {e}")
            return None

if __name__ == "__main__":
    handler = CanHandler("slcan")
    handler.init()
    
    # 수신 예시
    while(True):
        message= handler.recv()
        if(message):
            print(message)

    # 송신 예시
    # 단발 송신 
    while(True):
        signal = [0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08]
        handler.send(0x111, signal)
    
    # 주기 송신
    signal = [0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08]
    hanlder.send(0x111, signal, 20)

    while(True):
        pass