"""Send Python code to Blender via TCP socket (port 9876)."""
import socket
import json
import sys


def send_code(code: str):
    """Send Python code to Blender and get response."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(30)
    try:
        sock.connect(("127.0.0.1", 9876))
        command = json.dumps({
            "type": "execute_code",
            "params": {"code": code}
        })
        sock.sendall(command.encode("utf-8"))

        # Receive response
        buffer = b""
        while True:
            try:
                data = sock.recv(8192)
                if not data:
                    break
                buffer += data
            except socket.timeout:
                break

        response = json.loads(buffer.decode("utf-8"))
        return response
    finally:
        sock.close()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as f:
            code = f.read()
    else:
        code = sys.stdin.read()

    result = send_code(code)
    print(json.dumps(result, indent=2, ensure_ascii=False))
