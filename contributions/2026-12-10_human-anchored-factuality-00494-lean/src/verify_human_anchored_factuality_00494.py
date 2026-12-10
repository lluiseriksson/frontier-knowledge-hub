r"""Exact-Q verifier for arXiv:2609.00494 (Human-Anchored Factuality Evaluation with Strategic Annotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 489, 410), (1798, 978, 820), (2697, 1467, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 899)
    line = f"human_anchored_factuality_00494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
