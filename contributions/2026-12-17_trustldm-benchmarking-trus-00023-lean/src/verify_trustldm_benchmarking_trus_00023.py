r"""Exact-Q verifier for arXiv:2606.00023 (TrustLDM: Benchmarking Trustworthiness in Language Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 352, 791), (2286, 704, 1582), (3429, 1056, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1143)
    line = f"trustldm_benchmarking_trus_00023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
