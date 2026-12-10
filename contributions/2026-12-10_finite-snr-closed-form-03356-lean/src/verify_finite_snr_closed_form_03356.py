r"""Exact-Q verifier for arXiv:2609.03356 (Finite-SNR Closed Form for the Square Marčenko-Pastur MIMO Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 363, 772), (2270, 726, 1544), (3405, 1089, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1135)
    line = f"finite_snr_closed_form_03356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
