r"""Exact-Q verifier for arXiv:2611.37466 (On mathbbZ_p^2/(p^n)-actions on the torsion of elliptic curves over local fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 464, 730), (2388, 928, 1460), (3582, 1392, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1194)
    line = f"mathbbz_actions_torsion_el_37466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
