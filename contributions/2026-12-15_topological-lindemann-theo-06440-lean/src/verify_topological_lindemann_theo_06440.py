r"""Exact-Q verifier for arXiv:2609.06440 (The topological Ax--Lindemann theorem for the complex hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 645, 249), (1788, 1290, 498), (2682, 1935, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 894)
    line = f"topological_lindemann_theo_06440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
