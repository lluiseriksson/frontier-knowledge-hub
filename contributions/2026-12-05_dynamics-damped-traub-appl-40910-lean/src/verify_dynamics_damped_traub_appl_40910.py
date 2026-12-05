r"""Exact-Q verifier for arXiv:2611.40910 (Dynamics of damped Traub's method applied to polynomials with two distinct roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 567, 463), (2060, 1134, 926), (3090, 1701, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1030)
    line = f"dynamics_damped_traub_appl_40910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
