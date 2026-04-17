from scapy.all import *

packets = rdpcap("capture.pcap")

for i, pkt in enumerate(packets):
    print(f"\nPacket {i+1}:")

    if IP in pkt:
        ip = pkt[IP]
        original = ip.chksum

        del ip.chksum
        recalculated = IP(bytes(ip)).chksum

        print(f"IP -> Original: {original}, Recalculated: {recalculated}")

    if TCP in pkt:
        tcp = pkt[TCP]
        original = tcp.chksum

        del tcp.chksum
        recalculated = TCP(bytes(tcp)).chksum

        print(f"TCP -> Original: {original}, Recalculated: {recalculated}")

    if UDP in pkt:
        udp = pkt[UDP]
        original = udp.chksum

        del udp.chksum
        recalculated = UDP(bytes(udp)).chksum

        print(f"UDP -> Original: {original}, Recalculated: {recalculated}")