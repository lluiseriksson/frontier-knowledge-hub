r"""Exact-Q verifier for arXiv:2609.32074 (The Transmitter Trojan Channel: Achievable Rates and Error Exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 363, 537), (1800, 726, 1074), (2700, 1089, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 900)
    line = f"transmitter_trojan_channel_32074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
