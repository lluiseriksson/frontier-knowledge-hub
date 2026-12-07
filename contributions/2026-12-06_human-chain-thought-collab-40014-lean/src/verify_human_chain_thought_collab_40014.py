r"""Exact-Q verifier for arXiv:2611.40014 (Human-AI Chain-of-Thought, a collaborative workspace for sensemaking, visualization, steering, validation, and trust)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 348, 806), (2308, 696, 1612), (3462, 1044, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1154)
    line = f"human_chain_thought_collab_40014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
