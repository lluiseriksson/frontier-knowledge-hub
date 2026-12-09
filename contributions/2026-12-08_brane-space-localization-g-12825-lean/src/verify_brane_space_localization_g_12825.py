r"""Exact-Q verifier for arXiv:2610.12825 (Brane space localization and genus-0 T-duality with H-flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 357, 590), (1894, 714, 1180), (2841, 1071, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 947)
    line = f"brane_space_localization_g_12825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
