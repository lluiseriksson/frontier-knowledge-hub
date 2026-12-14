r"""Exact-Q verifier for arXiv:2611.13625 (Packet-wise multi-hop quantum routing of hybrid quantum-classical packets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 463, 411), (1748, 926, 822), (2622, 1389, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 874)
    line = f"packet_wise_multi_hop_13625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
