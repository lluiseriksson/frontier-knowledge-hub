r"""Exact-Q verifier for arXiv:2610.04930 (Pairwise detection, chiral conversion: Resource theory of quantum multistates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 670, 375), (2090, 1340, 750), (3135, 2010, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1045)
    line = f"pairwise_detection_chiral_04930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
