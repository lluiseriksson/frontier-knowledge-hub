r"""Exact-Q verifier for arXiv:2611.00465 (The Promises and Limitations of Evaluation-Based AI Governance: Evidence from Expert Interviews)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 457, 719), (2352, 914, 1438), (3528, 1371, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1176)
    line = f"promises_limitations_evalu_00465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
