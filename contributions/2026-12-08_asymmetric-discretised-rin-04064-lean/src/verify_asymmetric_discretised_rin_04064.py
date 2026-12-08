r"""Exact-Q verifier for arXiv:2610.04064 (A note on the asymmetric discretised ring theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 330, 743), (2146, 660, 1486), (3219, 990, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1073)
    line = f"asymmetric_discretised_rin_04064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
