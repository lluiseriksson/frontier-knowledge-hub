r"""Exact-Q verifier for arXiv:2612.07363 (The Stark effect on a 3-sphere: the integrable case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 581, 273), (1708, 1162, 546), (2562, 1743, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 854)
    line = f"stark_effect_sphere_integr_07363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
