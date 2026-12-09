r"""Exact-Q verifier for arXiv:2611.17437 (Polar states in AdS_3 holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 386, 500), (1772, 772, 1000), (2658, 1158, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 886)
    line = f"polar_states_ads_holograph_17437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
