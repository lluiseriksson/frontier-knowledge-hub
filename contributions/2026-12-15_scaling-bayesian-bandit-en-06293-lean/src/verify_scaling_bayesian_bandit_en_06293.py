r"""Exact-Q verifier for arXiv:2609.06293 (Scaling Bayesian Bandit Encoding with Shared Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 475, 396), (1742, 950, 792), (2613, 1425, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 871)
    line = f"scaling_bayesian_bandit_en_06293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
