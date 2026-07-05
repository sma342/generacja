import socket
from generated.message import Telemetry


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("127.0.0.1", 5000))
        server.listen(1)
        print("Server listening on 127.0.0.1:5000")
        conn, addr = server.accept()
        with conn:
            data = b""
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                data += chunk
            if data:
                payload = Telemetry.deserialize(data)
                print(f"Server received: {payload.device_id}, {payload.name}, {payload.temperature}, {payload.active}")
                reply = Telemetry(payload.device_id, f"{payload.name}-ack", payload.temperature + 1.0, not payload.active)
                conn.sendall(reply.serialize())
            conn.shutdown(socket.SHUT_WR)


if __name__ == "__main__":
    main()
