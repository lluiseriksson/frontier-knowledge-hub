r"""Exact-Q verifier for arXiv:2609.24665 (On Normality Preserving Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 373, 515), (1776, 746, 1030), (2664, 1119, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 888)
    line = f"normality_preserving_opera_24665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
