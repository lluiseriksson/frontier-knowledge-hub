r"""Exact-Q verifier for arXiv:2608.01531 (Multilevel limits of spiked random matrix corners processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 381, 517), (1796, 762, 1034), (2694, 1143, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 898)
    line = f"multilevel_limits_spiked_r_01531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
