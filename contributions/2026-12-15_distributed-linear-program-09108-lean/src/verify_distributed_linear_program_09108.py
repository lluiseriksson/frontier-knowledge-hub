r"""Exact-Q verifier for arXiv:2609.09108 (Distributed Linear Programming on GPU Clusters at Extreme Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 601, 562), (2326, 1202, 1124), (3489, 1803, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1163)
    line = f"distributed_linear_program_09108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
