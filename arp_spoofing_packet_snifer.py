import scapy.all as scapy

mac_cache = {}

def get_mac(ip):
    if ip in mac_cache:
        return mac_cache[ip]
        
    try:
        arp_request = scapy.ARP(pdst=ip)
        broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
        arp_request_broadcast = broadcast / arp_request
        answered_list = scapy.srp(arp_request_broadcast, timeout=1, verbose=False)[0]
        
        if answered_list:
            real_mac = answered_list[0][1].hwsrc
            mac_cache[ip] = real_mac
            return real_mac
    except Exception:
        pass
        
    return None

def process_sniffed_packet(packet):
    if packet.haslayer(scapy.ARP):
        if packet[scapy.ARP].op == 2:
            sender_ip = packet[scapy.ARP].psrc
            response_mac = packet[scapy.ARP].hwsrc
            
            print(f"[DEBUG] Received ARP Response from IP: {sender_ip} | MAC: {response_mac}")
            
            real_mac = get_mac(sender_ip)
            
            if real_mac and real_mac.lower() != response_mac.lower():
                print("\n[!!!] ⚠️ ALERT: ARP SPOOFING DETECTED ⚠️ [!!!]")
                print(f"[*] IP Address: {sender_ip}")
                print(f"[*] Real MAC Address: {real_mac}")
                print(f"[*] Fake MAC Address (HACKER): {response_mac}")
                print("-" * 40)

def sniff():
    print("[*] Starting ARP Sniffer on all available interfaces...")
    print("[*] Waiting for ARP packets...\n")
    scapy.sniff(filter="arp", store=False, prn=process_sniffed_packet)

if __name__ == "__main__":
    try:
        sniff()
    except KeyboardInterrupt:
        print("\n[*] Sniffing stopped by user.")