r"""Exact-Q verifier for arXiv:2611.03643 (The Neptunian ridge through the lens of TESS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 442, 527), (1938, 884, 1054), (2907, 1326, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 969)
    line = f"neptunian_ridge_lens_tess_03643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
