import socket
import struct
import time
from generated.message import Telemetry


def send_frame(sock: socket.socket, payload: bytes) -> None:
    header = struct.pack("<I", len(payload))
    sock.sendall(header + payload)


def recv_frame(sock: socket.socket) -> bytes:
    header = b""
    while len(header) < 4:
        chunk = sock.recv(4 - len(header))
        if not chunk:
            raise ConnectionError("peer closed connection")
        header += chunk

    size = struct.unpack("<I", header)[0]
    body = b""
    while len(body) < size:
        chunk = sock.recv(size - len(body))
        if not chunk:
            raise ConnectionError("peer closed connection")
        body += chunk
    return body


def main() -> None:
    payload = Telemetry(7, "sensor", 21.5, True)
    last_error = None
    for _ in range(10):
        try:
            with socket.create_connection(("127.0.0.1", 5000), timeout=2) as sock:
                send_frame(sock, payload.serialize())
                response = recv_frame(sock)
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
