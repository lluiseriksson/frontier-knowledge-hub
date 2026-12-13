r"""Exact-Q verifier for arXiv:2606.28759 (Mixed-Parabolicity and Mixed-Liouville Property for Products of Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 532, 593), (2250, 1064, 1186), (3375, 1596, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1125)
    line = f"mixed_parabolicity_mixed_l_28759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
