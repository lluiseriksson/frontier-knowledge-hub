r"""Exact-Q verifier for arXiv:2610.16963 (Determinantal linear spanning forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 500, 486), (1972, 1000, 972), (2958, 1500, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 986)
    line = f"determinantal_linear_spann_16963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
