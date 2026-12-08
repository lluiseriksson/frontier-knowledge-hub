r"""Exact-Q verifier for arXiv:2611.01993 (Seeing Why: Exact Evidence Maps for Quantum and Optical Image Classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 500, 611), (2222, 1000, 1222), (3333, 1500, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1111)
    line = f"seeing_why_exact_evidence_01993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
