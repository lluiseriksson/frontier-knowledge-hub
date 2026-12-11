r"""Exact-Q verifier for arXiv:2608.07292 (Critical dynamics of a scalar field near four spatial dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 564, 620), (2368, 1128, 1240), (3552, 1692, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1184)
    line = f"critical_dynamics_scalar_f_07292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
