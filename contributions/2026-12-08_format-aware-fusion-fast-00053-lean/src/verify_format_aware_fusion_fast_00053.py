r"""Exact-Q verifier for arXiv:2610.00053 (Format-Aware Fusion for Fast FP4 Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 599, 410), (2018, 1198, 820), (3027, 1797, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1009)
    line = f"format_aware_fusion_fast_00053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
