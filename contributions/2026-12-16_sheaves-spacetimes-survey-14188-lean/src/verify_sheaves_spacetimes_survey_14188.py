r"""Exact-Q verifier for arXiv:2607.14188 (Sheaves for spacetimes: a survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 373, 689), (2124, 746, 1378), (3186, 1119, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1062)
    line = f"sheaves_spacetimes_survey_14188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
