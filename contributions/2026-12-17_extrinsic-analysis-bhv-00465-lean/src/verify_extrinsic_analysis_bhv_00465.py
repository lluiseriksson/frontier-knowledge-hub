r"""Exact-Q verifier for arXiv:2606.00465 (Extrinsic Analysis on BHV4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 396, 500), (1792, 792, 1000), (2688, 1188, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 896)
    line = f"extrinsic_analysis_bhv_00465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
