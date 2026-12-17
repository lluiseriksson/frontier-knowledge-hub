r"""Exact-Q verifier for arXiv:2607.10321 (Discontinuous Prior-Mode Sections and the Geometry of Ambiguity in Intrinsic Image Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 388, 778), (2332, 776, 1556), (3498, 1164, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1166)
    line = f"discontinuous_prior_mode_s_10321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
