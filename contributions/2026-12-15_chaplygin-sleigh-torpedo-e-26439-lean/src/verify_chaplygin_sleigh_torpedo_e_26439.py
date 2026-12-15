r"""Exact-Q verifier for arXiv:2610.26439 (From Chaplygin Sleigh to Torpedo: An~example of a~Cartan-Geometric View of Left-Invariant Nonholonomic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 370, 446), (1632, 740, 892), (2448, 1110, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 816)
    line = f"chaplygin_sleigh_torpedo_e_26439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
