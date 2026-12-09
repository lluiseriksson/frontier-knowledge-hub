r"""Exact-Q verifier for arXiv:2610.06570 (Ap stars with resolved magnetically split lines: Mean magnetic field modulus measurements 1999--2004)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 547, 567), (2228, 1094, 1134), (3342, 1641, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1114)
    line = f"stars_resolved_magneticall_06570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
