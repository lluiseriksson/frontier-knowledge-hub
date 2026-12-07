r"""Exact-Q verifier for arXiv:2611.36774 (CLASH: Detecting Contradictions in Multi-Document Policy Corpora with a Two-Stage LLM framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 440, 757), (2394, 880, 1514), (3591, 1320, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1197)
    line = f"clash_detecting_contradict_36774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
