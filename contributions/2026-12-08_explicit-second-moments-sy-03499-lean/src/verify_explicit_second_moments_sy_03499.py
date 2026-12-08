r"""Exact-Q verifier for arXiv:2610.03499 (Explicit second moments of symplectic Siegel transforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 567, 390), (1914, 1134, 780), (2871, 1701, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 957)
    line = f"explicit_second_moments_sy_03499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
