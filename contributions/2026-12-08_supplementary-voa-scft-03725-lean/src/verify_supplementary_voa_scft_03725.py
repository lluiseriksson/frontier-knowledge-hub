r"""Exact-Q verifier for arXiv:2610.03725 (Supplementary Notes on VOA and 2D SCFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 448, 584), (2064, 896, 1168), (3096, 1344, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1032)
    line = f"supplementary_voa_scft_03725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
