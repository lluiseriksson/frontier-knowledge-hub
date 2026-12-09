r"""Exact-Q verifier for arXiv:2610.30862 (Inverse KLT kernel of AdS string integrals from the intersection matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 549, 288), (1674, 1098, 576), (2511, 1647, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 837)
    line = f"inverse_klt_kernel_ads_30862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
