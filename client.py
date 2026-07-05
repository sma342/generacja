import socket
import time
from generated.message import Telemetry


def main() -> None:
    payload = Telemetry(7, "sensor", 21.5, True)
    last_error = None
    for _ in range(10):
        try:
            with socket.create_connection(("127.0.0.1", 5000), timeout=2) as sock:
                sock.sendall(payload.serialize())
                response = b""
                while True:
                    chunk = sock.recv(4096)
                    if not chunk:
                        break
                    response += chunk
                reply = Telemetry.deserialize(response)
                print(f"Client sent: {payload.device_id}, {payload.name}, {payload.temperature}, {payload.active}")
                print(f"Client received: {reply.device_id}, {reply.name}, {reply.temperature}, {reply.active}")
                return
        except (ConnectionRefusedError, TimeoutError, OSError) as exc:
            last_error = exc
            time.sleep(0.2)
    raise last_error


if __name__ == "__main__":
    main()
