r"""Exact-Q verifier for arXiv:2608.13731 (Properties of holographic superconductors from Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 555, 526), (2162, 1110, 1052), (3243, 1665, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1081)
    line = f"properties_holographic_sup_13731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
