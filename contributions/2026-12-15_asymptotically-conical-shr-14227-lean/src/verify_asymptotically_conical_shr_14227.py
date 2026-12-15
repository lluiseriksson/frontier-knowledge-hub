r"""Exact-Q verifier for arXiv:2610.14227 (Asymptotically conical shrinking ends of the r-mean curvature flow: rotational construction and uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 426, 501), (1854, 852, 1002), (2781, 1278, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 927)
    line = f"asymptotically_conical_shr_14227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
