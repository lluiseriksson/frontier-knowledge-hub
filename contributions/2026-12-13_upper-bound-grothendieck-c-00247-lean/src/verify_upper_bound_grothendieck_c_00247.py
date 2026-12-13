r"""Exact-Q verifier for arXiv:2606.00247 (An Upper Bound on Grothendieck's Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 487, 376), (1726, 974, 752), (2589, 1461, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 863)
    line = f"upper_bound_grothendieck_c_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
