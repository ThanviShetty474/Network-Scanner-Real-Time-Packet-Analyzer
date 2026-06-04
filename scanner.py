from scapy.all import ARP, Ether, srp

def run_scanner():

    target_ip = "192.168.1.0/24"

    arp = ARP(pdst=target_ip)

    ether = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = ether / arp

    result = srp(packet, timeout=3, verbose=False)[0]

    print("\nActive Devices")
    print("-" * 50)

    for sent, received in result:
        print(f"IP: {received.psrc}\tMAC: {received.hwsrc}")