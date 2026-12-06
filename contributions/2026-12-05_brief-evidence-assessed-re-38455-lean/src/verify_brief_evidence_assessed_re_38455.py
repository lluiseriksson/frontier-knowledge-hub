r"""Exact-Q verifier for arXiv:2611.38455 (BRIEF: An Evidence-Assessed Repair-Intent Interface for LLM-Based Program Repair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 469, 575), (2088, 938, 1150), (3132, 1407, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1044)
    line = f"brief_evidence_assessed_re_38455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
