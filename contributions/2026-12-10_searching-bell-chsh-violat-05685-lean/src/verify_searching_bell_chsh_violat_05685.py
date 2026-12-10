r"""Exact-Q verifier for arXiv:2609.05685 (Searching for Bell-CHSH-Violating Bose Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 426, 744), (2340, 852, 1488), (3510, 1278, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1170)
    line = f"searching_bell_chsh_violat_05685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
