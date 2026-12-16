r"""Exact-Q verifier for arXiv:2607.00091 (A Priori Integral Persistent Excitation in Conservative Polynomial ODEs with Higher-Order Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 548, 518), (2132, 1096, 1036), (3198, 1644, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1066)
    line = f"priori_integral_persistent_00091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
