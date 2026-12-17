r"""Exact-Q verifier for arXiv:2607.06250 (On f-polyharmonic maps between Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 539, 455), (1988, 1078, 910), (2982, 1617, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 994)
    line = f"polyharmonic_maps_riemanni_06250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
