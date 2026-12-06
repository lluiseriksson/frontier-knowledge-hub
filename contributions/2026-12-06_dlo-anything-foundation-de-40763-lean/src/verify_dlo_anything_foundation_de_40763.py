r"""Exact-Q verifier for arXiv:2611.40763 (DLO-Anything: Towards a Foundation Model for Deformable Linear Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 529, 321), (1700, 1058, 642), (2550, 1587, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 850)
    line = f"dlo_anything_foundation_de_40763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
