import socket
import threading

PORT = 8080
HOST = ""

def comprobarip(HOST, PORT):
    try:
        socket.create_connection((HOST, PORT), timeout=5)
        return True
    except socket.gaierror:
        print("--Error--")
        return False
    except socket.timeout:
        print("--Error--")
        return False
    except ConnectionRefusedError:
        print("--Error--")
        return False

def listen(sock):
    while True:
        data=sock.recv(1024)
        if not data:
            break
        print(data.decode().strip())
        print()

def main():
    Usr = input("-> Ingrese su nombre: ")
    conect = False
    while conect == False:
        HOST = input("-> Ingrese IP del servidor: ")
        conect = comprobarip(HOST, PORT)
        
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        threading.Thread(target=listen, args=(s,), daemon=True).start()
        print(f"Connecting to -> {HOST}:{PORT}")
        s.sendall((Usr + "\n").encode("utf-8"))

        print("write something, or 'EXIT' to close: ")
        while True:
            msg = input("> ")

            if msg == "EXIT":
                break

            s.sendall((msg + "\n").encode("utf-8"))

if __name__ == "__main__":
    main()
