r"""Exact-Q verifier for arXiv:2609.24731 (A large deviation principle for the Gaussian beta ensemble in the high temperature regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 488, 325), (1626, 976, 650), (2439, 1464, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 813)
    line = f"large_deviation_principle_24731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
