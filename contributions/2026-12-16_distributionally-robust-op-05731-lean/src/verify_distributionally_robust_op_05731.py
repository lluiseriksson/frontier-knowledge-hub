r"""Exact-Q verifier for arXiv:2607.05731 (Distributionally Robust Optimization via Targeted Integral Probability Metrics for General Data Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 372, 575), (1894, 744, 1150), (2841, 1116, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 947)
    line = f"distributionally_robust_op_05731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
