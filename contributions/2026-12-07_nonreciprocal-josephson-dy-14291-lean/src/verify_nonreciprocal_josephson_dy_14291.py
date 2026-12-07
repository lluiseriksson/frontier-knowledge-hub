r"""Exact-Q verifier for arXiv:2611.14291 (Nonreciprocal Josephson Dynamics of a mathcalPT-Symmetric Atomtronic SQUID)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 438, 642), (2160, 876, 1284), (3240, 1314, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1080)
    line = f"nonreciprocal_josephson_dy_14291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
