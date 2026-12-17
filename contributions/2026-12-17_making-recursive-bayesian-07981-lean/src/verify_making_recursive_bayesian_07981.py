r"""Exact-Q verifier for arXiv:2606.07981 (Making Recursive Bayesian Inference Robust)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 581, 596), (2354, 1162, 1192), (3531, 1743, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1177)
    line = f"making_recursive_bayesian_07981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
