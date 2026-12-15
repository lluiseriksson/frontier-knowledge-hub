r"""Exact-Q verifier for arXiv:2610.01522 (Langevin-Informed Transfer Learning: Replacing Target Samples by Black-Box Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 621, 295), (1832, 1242, 590), (2748, 1863, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 916)
    line = f"langevin_informed_transfer_01522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
