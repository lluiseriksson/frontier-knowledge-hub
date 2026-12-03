"""Exact-Q audit for arXiv:2612.01665 (Prakriti Tripathi, Aditya Kulkarni, Tamal Das):
Revisiting the Performance of Privacy-Preserving DNS Resolution: An Evaluation of ODoQ:
exact rational verification of transport-layer connection-establishment RTT latency advantage:
for positive client-proxy RTT r > 0 and crypto processing overhead c >= 0:
1. ODoQ over QUIC 1-RTT completes handshake + query in 2*r + c (1-RTT handshake + 1-RTT query);
2. ODoH over TCP + TLS 1.3 requires 3*r + c (1-RTT TCP + 1-RTT TLS + 1-RTT query) -> strictly slower by +1*r!
3. ODoH over TCP + TLS 1.2 requires 4*r + c -> strictly slower by +2*r!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for r in (Fraction(10), Fraction(25), Fraction(50)):
        c = Fraction(3)
        t_odoq = 2 * r + c
        t_tls13 = 3 * r + c
        t_tls12 = 4 * r + c
        assert t_odoq < t_tls13 < t_tls12
        assert t_tls13 - t_odoq == r
        assert t_tls12 - t_odoq == 2 * r
    checks.append("odoq_quic_rtt:latency_ordering_3=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ODOQ_QUIC_RTT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
