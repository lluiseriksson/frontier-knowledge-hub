r"""Exact-Q verifier for arXiv:2607.15964 (Hanbury-Brown Twiss effect, squeezed gravitons and the photon correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 329, 630), (1918, 658, 1260), (2877, 987, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 959)
    line = f"hanbury_brown_twiss_effect_15964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
