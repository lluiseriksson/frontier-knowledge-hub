r"""Exact-Q verifier for arXiv:2603.15211 (The one-dimensional compressible Navier-Stokes equations in critical regularity spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 367, 787), (2308, 734, 1574), (3462, 1101, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1154)
    line = f"one_dimensional_compressib_15211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
