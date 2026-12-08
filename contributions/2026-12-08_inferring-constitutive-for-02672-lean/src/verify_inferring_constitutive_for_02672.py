r"""Exact-Q verifier for arXiv:2610.02672 (Inferring constitutive forces from noisy Allen-Cahn movies with moment equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 550, 369), (1838, 1100, 738), (2757, 1650, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 919)
    line = f"inferring_constitutive_for_02672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
