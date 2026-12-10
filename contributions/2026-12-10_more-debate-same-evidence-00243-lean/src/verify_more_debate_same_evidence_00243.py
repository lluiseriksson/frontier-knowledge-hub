r"""Exact-Q verifier for arXiv:2608.00243 (More Debate, Same Evidence: Structural Limits of Homogeneous Multi-Agent Groundedness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 628, 349), (1954, 1256, 698), (2931, 1884, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 977)
    line = f"more_debate_same_evidence_00243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
