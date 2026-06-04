from scapy.all import sniff
from scapy.layers.inet import IP

packet_count = 0

def get_protocol_name(proto):
    protocols = {
        1: "ICMP",
        6: "TCP",
        17: "UDP"
    }
    return protocols.get(proto, f"Unknown ({proto})")

def packet_callback(packet):
    global packet_count

    if packet.haslayer(IP):
        packet_count += 1

        print("\nPacket Number:", packet_count)
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("Protocol:", get_protocol_name(packet[IP].proto))
        print("Packet Size:", len(packet), "bytes")
        print("-" * 50)

def run_sniffer():
    print("Real-Time Packet Analyzer Started")
    print("Press CTRL+C to stop\n")

    sniff(prn=packet_callback, store=False)