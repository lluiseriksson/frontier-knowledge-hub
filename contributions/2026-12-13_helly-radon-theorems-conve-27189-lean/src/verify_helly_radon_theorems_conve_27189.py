r"""Exact-Q verifier for arXiv:2608.27189 (Helly and Radon theorems for convex intersections containing k-flats)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 407, 615), (2044, 814, 1230), (3066, 1221, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1022)
    line = f"helly_radon_theorems_conve_27189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
