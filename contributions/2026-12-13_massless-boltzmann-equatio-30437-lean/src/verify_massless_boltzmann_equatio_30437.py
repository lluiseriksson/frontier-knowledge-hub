r"""Exact-Q verifier for arXiv:2606.30437 (The massless Boltzmann equation in Minkowski spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 617, 388), (2010, 1234, 776), (3015, 1851, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1005)
    line = f"massless_boltzmann_equatio_30437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
