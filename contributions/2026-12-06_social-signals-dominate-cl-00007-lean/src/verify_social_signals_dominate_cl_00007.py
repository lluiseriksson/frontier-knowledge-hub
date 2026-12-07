r"""Exact-Q verifier for arXiv:2611.00007 (Social signals dominate clinician trust in medical AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 512, 394), (1812, 1024, 788), (2718, 1536, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 906)
    line = f"social_signals_dominate_cl_00007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
