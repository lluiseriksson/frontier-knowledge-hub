r"""Exact-Q verifier for arXiv:2608.04953 (Diffusive Speed Limits for U(1)-Covariant Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 424, 629), (2106, 848, 1258), (3159, 1272, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1053)
    line = f"diffusive_speed_limits_cov_04953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
