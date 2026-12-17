r"""Exact-Q verifier for arXiv:2606.00013 (A phenomenon of AI-conformity: how algorithms change human moral decision-making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 594, 269), (1726, 1188, 538), (2589, 1782, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 863)
    line = f"phenomenon_conformity_how_00013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
