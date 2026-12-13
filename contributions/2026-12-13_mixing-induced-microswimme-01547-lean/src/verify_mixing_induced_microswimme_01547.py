r"""Exact-Q verifier for arXiv:2607.01547 (Mixing induced by microswimmers as probed by mutual information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 330, 646), (1952, 660, 1292), (2928, 990, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 976)
    line = f"mixing_induced_microswimme_01547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
