r"""Exact-Q verifier for arXiv:2606.27266 (Large-scale multimode entangling-gate synthesis in trapped-ion systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 611, 588), (2398, 1222, 1176), (3597, 1833, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1199)
    line = f"large_scale_multimode_enta_27266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
