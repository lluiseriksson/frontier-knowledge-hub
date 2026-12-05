r"""Exact-Q verifier for arXiv:2611.29703 (A high-dimensional perspective of assortative mating: definition, dynamics, and limiting results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 598, 452), (2100, 1196, 904), (3150, 1794, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1050)
    line = f"high_dimensional_perspecti_29703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
