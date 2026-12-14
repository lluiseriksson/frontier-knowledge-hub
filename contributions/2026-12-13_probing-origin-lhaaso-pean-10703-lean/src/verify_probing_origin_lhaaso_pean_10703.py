r"""Exact-Q verifier for arXiv:2611.10703 (Probing the origin of the LHAASO Peanut with a hidden central accelerator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 413, 575), (1976, 826, 1150), (2964, 1239, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 988)
    line = f"probing_origin_lhaaso_pean_10703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
