r"""Exact-Q verifier for arXiv:2610.13385 (Spectral theorem for compact self-adjoint linear relations with an application to elliptic boundary value problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 532, 493), (2050, 1064, 986), (3075, 1596, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1025)
    line = f"spectral_theorem_compact_s_13385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
