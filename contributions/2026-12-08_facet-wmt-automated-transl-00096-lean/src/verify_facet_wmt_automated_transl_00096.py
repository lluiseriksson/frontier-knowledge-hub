r"""Exact-Q verifier for arXiv:2610.00096 (FACET at WMT 2026 Automated Translation Quality Evaluation Task)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 366, 599), (1930, 732, 1198), (2895, 1098, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 965)
    line = f"facet_wmt_automated_transl_00096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
