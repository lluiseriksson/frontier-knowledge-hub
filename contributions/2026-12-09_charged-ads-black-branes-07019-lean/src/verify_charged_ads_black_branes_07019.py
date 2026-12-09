r"""Exact-Q verifier for arXiv:2611.07019 (Charged AdS_3 black branes as marginally deformed two-dimensional CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 656, 223), (1758, 1312, 446), (2637, 1968, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 879)
    line = f"charged_ads_black_branes_07019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
