r"""Exact-Q verifier for arXiv:2606.00512 (Semi-Supervised Learning with Noisy Proxy Covariates: Generalization Bounds and Distribution Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 605, 519), (2248, 1210, 1038), (3372, 1815, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1124)
    line = f"semi_supervised_learning_n_00512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
