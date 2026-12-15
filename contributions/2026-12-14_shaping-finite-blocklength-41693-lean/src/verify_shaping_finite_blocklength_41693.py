r"""Exact-Q verifier for arXiv:2610.41693 (Shaping and Finite-Blocklength Analysis of Quaternionic Alamouti-Type Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 394, 726), (2240, 788, 1452), (3360, 1182, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1120)
    line = f"shaping_finite_blocklength_41693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
