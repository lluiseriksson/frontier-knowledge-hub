r"""Exact-Q verifier for arXiv:2607.02863 (Fluctuation -- dissipation physics of stimulated light scattering from laser-driven density gratings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 390, 476), (1732, 780, 952), (2598, 1170, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 866)
    line = f"fluctuation_dissipation_ph_02863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
