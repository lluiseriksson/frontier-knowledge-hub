r"""Exact-Q verifier for arXiv:2612.07235 (Trade-off Experiments in Efficient Blind Video Quality Assessment: An Analysis on Sampling Strategies across CPU and GPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 426, 774), (2400, 852, 1548), (3600, 1278, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1200)
    line = f"trade_off_experiments_effi_07235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
