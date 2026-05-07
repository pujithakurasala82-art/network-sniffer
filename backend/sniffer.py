from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

captured_packets = []

def process_packet(packet):
    try:
        if packet.haslayer(IP):
            data = {
                "src": packet[IP].src,
                "dst": packet[IP].dst,
                "protocol": "OTHER",
                "payload": ""
            }

            # Detect protocol
            if packet.haslayer(TCP):
                data["protocol"] = "TCP"
            elif packet.haslayer(UDP):
                data["protocol"] = "UDP"
            elif packet.haslayer(ICMP):
                data["protocol"] = "ICMP"

            # Extract payload safely
            if packet.haslayer(Raw):
                payload = packet[Raw].load
                data["payload"] = str(payload[:50])

            captured_packets.append(data)

            # Limit memory usage
            if len(captured_packets) > 50:
                captured_packets.pop(0)

    except Exception as e:
        print("Error processing packet:", e)


def start_sniffing():
    print("Sniffer started... (Run as Administrator)")
    
    sniff(
        prn=process_packet,
        store=False,
        iface=None   # auto-detect interface
    )