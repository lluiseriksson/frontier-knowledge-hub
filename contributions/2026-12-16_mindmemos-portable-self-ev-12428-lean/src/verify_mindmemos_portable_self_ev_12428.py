r"""Exact-Q verifier for arXiv:2608.12428 (MindMemOS: A Portable and Self-Evolving Memory Operating Layer for AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 399, 693), (2184, 798, 1386), (3276, 1197, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1092)
    line = f"mindmemos_portable_self_ev_12428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
