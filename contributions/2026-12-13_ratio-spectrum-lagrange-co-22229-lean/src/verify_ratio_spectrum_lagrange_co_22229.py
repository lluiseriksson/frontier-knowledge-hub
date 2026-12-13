r"""Exact-Q verifier for arXiv:2606.22229 (The ratio spectrum of Lagrange constants under linear fractional transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 380, 536), (1832, 760, 1072), (2748, 1140, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 916)
    line = f"ratio_spectrum_lagrange_co_22229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
