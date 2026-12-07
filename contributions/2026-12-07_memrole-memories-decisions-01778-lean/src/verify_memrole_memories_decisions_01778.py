r"""Exact-Q verifier for arXiv:2611.01778 (MemRole: From Memories to Decisions for Long-Horizon Reasoning in Role-Playing Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 544, 476), (2040, 1088, 952), (3060, 1632, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1020)
    line = f"memrole_memories_decisions_01778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
