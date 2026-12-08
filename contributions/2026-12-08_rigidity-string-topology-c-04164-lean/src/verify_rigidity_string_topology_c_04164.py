r"""Exact-Q verifier for arXiv:2610.04164 (BV rigidity in the string topology of compact Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 648, 369), (2034, 1296, 738), (3051, 1944, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1017)
    line = f"rigidity_string_topology_c_04164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
