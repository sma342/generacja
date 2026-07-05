import socket
from generated.message import Telemetry


def main() -> None:
    payload = Telemetry(7, "sensor", 21.5, True)
    with socket.create_connection(("127.0.0.1", 5000), timeout=5) as sock:
        sock.sendall(payload.serialize())
        response = sock.recv(4096)
        reply = Telemetry.deserialize(response)
        print(f"Client sent: {payload.device_id}, {payload.name}, {payload.temperature}, {payload.active}")
        print(f"Client received: {reply.device_id}, {reply.name}, {reply.temperature}, {reply.active}")


if __name__ == "__main__":
    main()
