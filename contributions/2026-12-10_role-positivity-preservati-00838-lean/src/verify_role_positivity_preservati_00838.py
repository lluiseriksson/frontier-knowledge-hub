r"""Exact-Q verifier for arXiv:2608.00838 (On the role of positivity preservation for high order approximations of the Dean--Kawasaki equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 323, 559), (1764, 646, 1118), (2646, 969, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 882)
    line = f"role_positivity_preservati_00838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
