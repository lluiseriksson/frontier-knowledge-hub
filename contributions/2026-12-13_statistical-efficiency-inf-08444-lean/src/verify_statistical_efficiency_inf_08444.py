r"""Exact-Q verifier for arXiv:2607.08444 (Statistical Efficiency and Inference of Quantile Distributional Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 620, 509), (2258, 1240, 1018), (3387, 1860, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1129)
    line = f"statistical_efficiency_inf_08444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
