from scanner import run_scanner
from packet_sniffer import run_sniffer

def menu():

    while True:

        print("\n===== Cyber Security Toolkit =====")
        print("1. Network Scanner")
        print("2. Packet Analyzer")
        print("3. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            run_scanner()

        elif choice == "2":
            run_sniffer()

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid Choice")

menu()