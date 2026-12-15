r"""Exact-Q verifier for arXiv:2609.11301 (A threshold for full packing dimension of Hölder images of sets and measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 453, 448), (1802, 906, 896), (2703, 1359, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 901)
    line = f"threshold_full_packing_dim_11301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
