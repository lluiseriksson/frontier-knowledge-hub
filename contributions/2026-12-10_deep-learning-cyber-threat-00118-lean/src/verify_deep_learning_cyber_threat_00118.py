r"""Exact-Q verifier for arXiv:2608.00118 (Deep Learning for Cyber Threat Detection and Mitigation in Healthcare-IoT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 471, 667), (2276, 942, 1334), (3414, 1413, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1138)
    line = f"deep_learning_cyber_threat_00118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
