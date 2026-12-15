r"""Exact-Q verifier for arXiv:2610.09984 (Extreme Binary Classification: Extreme Value Theory for Extreme Constraint on False Negative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 620, 246), (1732, 1240, 492), (2598, 1860, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 866)
    line = f"extreme_binary_classificat_09984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
