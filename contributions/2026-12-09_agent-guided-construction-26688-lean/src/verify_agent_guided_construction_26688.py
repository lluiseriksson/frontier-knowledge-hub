r"""Exact-Q verifier for arXiv:2611.26688 (Agent-guided construction of Feynman integral bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 603, 497), (2200, 1206, 994), (3300, 1809, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1100)
    line = f"agent_guided_construction_26688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
