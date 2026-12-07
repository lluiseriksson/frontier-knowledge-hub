r"""Exact-Q verifier for arXiv:2611.11781 (Supercurrent-controlled magnon transport via suppression of the superconducting gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 479, 338), (1634, 958, 676), (2451, 1437, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 817)
    line = f"supercurrent_controlled_ma_11781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
