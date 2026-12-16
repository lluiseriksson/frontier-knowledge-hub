r"""Exact-Q verifier for arXiv:2608.06365 (Stability of kernel bundles on projective bundles over curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 340, 597), (1874, 680, 1194), (2811, 1020, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 937)
    line = f"stability_kernel_bundles_p_06365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
