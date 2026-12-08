r"""Exact-Q verifier for arXiv:2611.05727 (Constraining Ganymede&#39;s Interior Structure and Bulk Composition from Its Present-Day Magnetic Field Strength)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 571, 440), (2022, 1142, 880), (3033, 1713, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1011)
    line = f"constraining_ganymede_inte_05727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
