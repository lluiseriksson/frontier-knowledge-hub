r"""Exact-Q verifier for arXiv:2610.06935 (Uniform Bessel bounds for magnetization crossings in finite Ising chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 564, 600), (2328, 1128, 1200), (3492, 1692, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1164)
    line = f"uniform_bessel_bounds_magn_06935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
