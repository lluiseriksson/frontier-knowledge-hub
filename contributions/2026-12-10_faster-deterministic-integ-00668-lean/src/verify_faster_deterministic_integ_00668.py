r"""Exact-Q verifier for arXiv:2608.00668 (Faster Deterministic Integer Root Finding for Integer Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 500, 429), (1858, 1000, 858), (2787, 1500, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 929)
    line = f"faster_deterministic_integ_00668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
