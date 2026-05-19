import time
from cipclient import CIPSocketClient


def measure_shutdown():
    cip = CIPSocketClient("127.0.0.1", 0x03)
    cip.start()
    time.sleep(0.5)  # Let it try to connect
    start = time.time()
    cip.stop()
    end = time.time()
    return end - start


print(f"Shutdown time: {measure_shutdown():.4f} seconds")
