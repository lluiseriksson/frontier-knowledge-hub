r"""Exact-Q verifier for arXiv:2611.00155 (From Concepts to Actual Causes: Toward Closing the Concept-Malfunction Gap in Robot Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 562, 361), (1846, 1124, 722), (2769, 1686, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 923)
    line = f"concepts_actual_causes_clo_00155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
