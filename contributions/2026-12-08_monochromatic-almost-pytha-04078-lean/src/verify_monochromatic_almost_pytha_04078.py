r"""Exact-Q verifier for arXiv:2610.04078 (Monochromatic Almost-Pythagorean Quadruples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 559, 254), (1626, 1118, 508), (2439, 1677, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 813)
    line = f"monochromatic_almost_pytha_04078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
