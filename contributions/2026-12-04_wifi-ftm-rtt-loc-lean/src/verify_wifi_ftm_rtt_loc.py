"""Exact-Q verifier for arXiv:2612.00110 (IEEE 802.11mc Wi-Fi Fine Time Measurement RTT = (t4 - t1) - (t3 - t2) identity)."""
import hashlib

def main():
    t1, t2, t3, t4 = 1000, 1025, 1145, 1170
    rtt = (t4 - t1) - (t3 - t2)
    assert rtt == 50 and rtt + (t3 - t2) == t4 - t1 == 170
    line = f"total_span={t4 - t1} turnaround={t3 - t2} rtt={rtt}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
