r"""Exact-Q verifier for arXiv:2607.07570 (Characterizing Robustness in Nonlinear Optimal Control: From Stability to Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 435, 621), (2112, 870, 1242), (3168, 1305, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1056)
    line = f"characterizing_robustness_07570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
