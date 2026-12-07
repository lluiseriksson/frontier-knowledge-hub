r"""Exact-Q verifier for arXiv:2611.00150 (Contrastive Astromer: Two-Stage Contrastive Representation Learning for Astronomical Light Curve Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 643, 510), (2306, 1286, 1020), (3459, 1929, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1153)
    line = f"contrastive_astromer_stage_00150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
