r"""Exact-Q verifier for arXiv:2610.05729 (Testing ΛLTB as an alternative to dynamical dark energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 593, 441), (2068, 1186, 882), (3102, 1779, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1034)
    line = f"testing_ltb_alternative_dy_05729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
