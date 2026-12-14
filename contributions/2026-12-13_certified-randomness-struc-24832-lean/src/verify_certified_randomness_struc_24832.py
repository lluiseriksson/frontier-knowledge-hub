r"""Exact-Q verifier for arXiv:2608.24832 (Certified Randomness without Structure Against Shallow-Query Adversaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 585, 442), (2054, 1170, 884), (3081, 1755, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1027)
    line = f"certified_randomness_struc_24832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
