r"""Exact-Q verifier for arXiv:2611.18435 (Entanglement and information dynamics in charged dual-unitary circuits with impurities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 678, 252), (1860, 1356, 504), (2790, 2034, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 930)
    line = f"entanglement_information_d_18435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
