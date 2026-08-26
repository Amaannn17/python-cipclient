import time
import threading
import queue
from cipclient import EventThread, CIPSocketClient

class MockCIP:
    def __init__(self):
        self.event_queue = queue.Queue()
        self.join_lock = threading.Lock()
        self.join = {
            "in": {"d": {}, "a": {}, "s": {}},
            "out": {"d": {}, "a": {}, "s": {}},
        }
        self._cip_packet = {
            "d": b"\x05\x00\x06\x00\x00\x03\x00",
            "db": b"\x05\x00\x06\x00\x00\x03\x27",
            "s": b"\x12\x00\x00\x00\x00\x00\x00\x34",
            "a": b"\x05\x00\x08\x00\x00\x05\x14",
        }
        self.buttons_lock = threading.Lock()
        self.buttons_pressed = {}
        self.connected = True
        self.restart_connection = False
        self.tx_queue = queue.Queue()

def measure():
    cip = MockCIP()

    for i in range(1000):
        cip.join["in"]["d"][i] = [0, lambda *args: None]

    event_thread = EventThread(cip)

    # Pre-populate queue
    for i in range(100000):
        cip.event_queue.put(("in", "d", i % 1000, i % 2))

    start_time = time.time()

    event_thread.start()

    while not cip.event_queue.empty():
        time.sleep(0.01)

    event_thread._stop_event.set()
    event_thread.join(timeout=1.0)
    end_time = time.time()

    return end_time - start_time

if __name__ == "__main__":
    t = measure()
    print(f"Time used for 100000 events: {t:.6f} seconds")
