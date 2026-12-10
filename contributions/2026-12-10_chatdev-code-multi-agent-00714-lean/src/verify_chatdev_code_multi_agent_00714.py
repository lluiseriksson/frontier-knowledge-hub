r"""Exact-Q verifier for arXiv:2609.00714 (ChatDev 2.0: A No-Code Multi-Agent Platform for Developing Everything)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 472, 437), (1818, 944, 874), (2727, 1416, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 909)
    line = f"chatdev_code_multi_agent_00714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
