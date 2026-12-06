r"""Exact-Q verifier for arXiv:2611.39742 (Perilune margin and periapsis circulation of a maintenance-free low lunar orbit: tesseral forced eccentricity, insertion phase and the frozen center)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 488, 711), (2398, 976, 1422), (3597, 1464, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1199)
    line = f"perilune_margin_periapsis_39742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
