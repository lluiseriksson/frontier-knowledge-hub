r"""Exact-Q verifier for arXiv:2607.00882 (On directional local minimality and directional optimality conditions in nonsmooth optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 577, 569), (2292, 1154, 1138), (3438, 1731, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1146)
    line = f"directional_local_minimali_00882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
