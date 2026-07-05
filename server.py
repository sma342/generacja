import socket
import struct
from generated.message import Telemetry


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


def send_frame(sock: socket.socket, payload: bytes) -> None:
    header = struct.pack("<I", len(payload))
    sock.sendall(header + payload)


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("127.0.0.1", 5000))
        server.listen(1)
        print("Server listening on 127.0.0.1:5000")
        conn, addr = server.accept()
        with conn:
            data = recv_frame(conn)
            payload = Telemetry.deserialize(data)
            print(f"Server received: {payload.device_id}, {payload.name}, {payload.temperature}, {payload.active}")
            reply = Telemetry(payload.device_id, f"{payload.name}-ack", payload.temperature + 1.0, not payload.active)
            send_frame(conn, reply.serialize())


if __name__ == "__main__":
    main()
