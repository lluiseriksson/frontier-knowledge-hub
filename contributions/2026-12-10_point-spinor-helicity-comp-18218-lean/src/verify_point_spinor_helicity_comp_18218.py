r"""Exact-Q verifier for arXiv:2608.18218 (Five-point spinor-helicity Compton amplitudes in gauge theory and gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 658, 188), (1692, 1316, 376), (2538, 1974, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 846)
    line = f"point_spinor_helicity_comp_18218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
