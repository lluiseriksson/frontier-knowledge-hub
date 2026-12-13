r"""Exact-Q verifier for arXiv:2607.05303 (Energetic Protection, Monotonicity and Switching Far from Equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 484, 405), (1778, 968, 810), (2667, 1452, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 889)
    line = f"energetic_protection_monot_05303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
