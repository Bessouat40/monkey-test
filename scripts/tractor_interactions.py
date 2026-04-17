import requests

URL = "http://127.0.0.1:8000/"

instructions = [
    "S(2, 1, E)",
    "A(10)",
    "G",
    "A(1)",
    "A(1)",
    "D",
    "D",
    "A(1)",
    "D",
    "A(2)",
]


def run_simulation():
    print("🚜 Tractor simulation in progress...\n")

    for instruction in instructions:
        print(f"Sending instruction: {instruction}")
        try:
            response = requests.post(URL, data=instruction.encode("utf-8"))

            if response.status_code == 200:
                print(f"✅ Response: {response.json()}")
            else:
                print(f"❌ Error {response.status_code} : {response.text}")

        except requests.exceptions.ConnectionError:
            print("\n🚨 Unable to connect to the server.")
            print(
                "Make sure your API is running with the command: uvicorn main:app"
            )
            break


if __name__ == "__main__":
    run_simulation()
