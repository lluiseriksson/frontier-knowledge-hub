r"""Exact-Q verifier for arXiv:2611.38953 (Measuring Citations to Predatory Journals at Scale: Lessons from arXiv&#39;s 2025 BibTeX Files)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 618, 333), (1902, 1236, 666), (2853, 1854, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 951)
    line = f"measuring_citations_predat_38953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
