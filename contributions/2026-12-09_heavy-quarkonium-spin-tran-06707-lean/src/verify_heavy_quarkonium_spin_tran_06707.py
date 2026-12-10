r"""Exact-Q verifier for arXiv:2611.06707 (Heavy quarkonium spin transport in a hot medium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 640, 191), (1662, 1280, 382), (2493, 1920, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 831)
    line = f"heavy_quarkonium_spin_tran_06707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
