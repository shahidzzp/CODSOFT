from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP


def analyze_packet(packet):
    print("=" * 60)

    if packet.haslayer(IP):
        ip = packet[IP]

        print(f"Source IP      : {ip.src}")
        print(f"Destination IP : {ip.dst}")

        if packet.haslayer(TCP):
            print("Protocol       : TCP")
            print(f"Source Port    : {packet[TCP].sport}")
            print(f"Destination Port : {packet[TCP].dport}")

        elif packet.haslayer(UDP):
            print("Protocol       : UDP")
            print(f"Source Port    : {packet[UDP].sport}")
            print(f"Destination Port : {packet[UDP].dport}")

        elif packet.haslayer(ICMP):
            print("Protocol       : ICMP")

        else:
            print(f"Protocol Number : {ip.proto}")

        print("Packet Summary:")
        print(packet.summary())


print("Network Packet Analyzer Started...")
print("Press Ctrl + C to stop.\n")

sniff(prn=analyze_packet, store=False)