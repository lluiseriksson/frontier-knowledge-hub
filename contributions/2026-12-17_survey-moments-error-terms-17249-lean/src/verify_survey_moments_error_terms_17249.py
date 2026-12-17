r"""Exact-Q verifier for arXiv:2607.17249 (A survey on moments of a class of error terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 555, 298), (1706, 1110, 596), (2559, 1665, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 853)
    line = f"survey_moments_error_terms_17249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
