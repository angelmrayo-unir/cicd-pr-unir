import urllib.request
import sys


def health_check(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            if response.status == 200:
                print("OK: Aplicacion disponible")
                return 0

            print("ERROR: Respuesta inesperada")
            return 1

    except Exception as error:
        print(f"ERROR: {error}")
        return 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python3 healthcheck.py URL")
        sys.exit(1)

    sys.exit(health_check(sys.argv[1]))
