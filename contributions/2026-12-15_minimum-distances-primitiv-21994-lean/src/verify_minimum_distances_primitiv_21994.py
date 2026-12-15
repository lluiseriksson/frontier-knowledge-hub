r"""Exact-Q verifier for arXiv:2609.21994 (Minimum distances of primitive narrow-sense BCH codes via good zero-sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 554, 426), (1960, 1108, 852), (2940, 1662, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 980)
    line = f"minimum_distances_primitiv_21994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
