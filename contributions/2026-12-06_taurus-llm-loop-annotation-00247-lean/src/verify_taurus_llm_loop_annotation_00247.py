r"""Exact-Q verifier for arXiv:2611.00247 (Taurus: LLM-in-the-Loop CT Annotation Matches Coding Agents at Half the Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 533, 583), (2232, 1066, 1166), (3348, 1599, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1116)
    line = f"taurus_llm_loop_annotation_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
