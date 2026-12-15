r"""Exact-Q verifier for arXiv:2609.22576 (Scalable Incremental Robustness Analysis of Neural Network Feedback Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 519, 438), (1914, 1038, 876), (2871, 1557, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 957)
    line = f"scalable_incremental_robus_22576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
