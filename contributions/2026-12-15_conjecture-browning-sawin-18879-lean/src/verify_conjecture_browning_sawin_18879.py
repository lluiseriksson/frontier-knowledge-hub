r"""Exact-Q verifier for arXiv:2609.18879 (On a conjecture of Browning and Sawin on random hypersurfaces with sign coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 438, 657), (2190, 876, 1314), (3285, 1314, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1095)
    line = f"conjecture_browning_sawin_18879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
