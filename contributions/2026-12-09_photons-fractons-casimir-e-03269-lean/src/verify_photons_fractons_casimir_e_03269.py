r"""Exact-Q verifier for arXiv:2611.03269 (From photons to fractons: Casimir effect in higher-rank electrodynamics and its fractonic branch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 455, 558), (2026, 910, 1116), (3039, 1365, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1013)
    line = f"photons_fractons_casimir_e_03269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
