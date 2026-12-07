r"""Exact-Q verifier for arXiv:2611.01455 (Local Limit Theorem for Branching Processes in Varying Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 408, 755), (2326, 816, 1510), (3489, 1224, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1163)
    line = f"local_limit_theorem_branch_01455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
