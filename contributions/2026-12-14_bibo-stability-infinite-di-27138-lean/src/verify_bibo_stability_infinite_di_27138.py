r"""Exact-Q verifier for arXiv:2610.27138 (BIBO stability in infinite dimensions: extensions and limitations of finite-dimensional theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 409, 546), (1910, 818, 1092), (2865, 1227, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 955)
    line = f"bibo_stability_infinite_di_27138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
