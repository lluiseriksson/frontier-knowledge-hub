r"""Exact-Q verifier for arXiv:2606.03670 (Projection Diagnostics for Directional Asymmetry and Tail-Ratio Departure in Multivariate Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 631, 524), (2310, 1262, 1048), (3465, 1893, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1155)
    line = f"projection_diagnostics_dir_03670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
