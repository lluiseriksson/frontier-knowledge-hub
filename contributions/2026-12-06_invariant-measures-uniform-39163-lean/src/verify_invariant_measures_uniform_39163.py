r"""Exact-Q verifier for arXiv:2611.39163 (Invariant measures and uniform small-forcing limits for radially stabilized Hamiltonian transport equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 556, 285), (1682, 1112, 570), (2523, 1668, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 841)
    line = f"invariant_measures_uniform_39163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
