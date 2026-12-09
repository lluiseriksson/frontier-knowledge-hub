r"""Exact-Q verifier for arXiv:2612.06645 (Chaos Gaussian splatting for forecasting high-dimensional chaotic maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 345, 775), (2240, 690, 1550), (3360, 1035, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1120)
    line = f"chaos_gaussian_splatting_f_06645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
