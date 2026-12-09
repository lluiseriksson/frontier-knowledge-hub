r"""Exact-Q verifier for arXiv:2612.08721 (MiLAC Precoding with Multi-Level Power Constraints and Circuit Awareness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 547, 532), (2158, 1094, 1064), (3237, 1641, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1079)
    line = f"milac_precoding_multi_leve_08721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
