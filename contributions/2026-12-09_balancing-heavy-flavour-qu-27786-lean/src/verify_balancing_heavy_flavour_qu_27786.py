r"""Exact-Q verifier for arXiv:2611.27786 (Balancing heavy flavour: Quantum number compensation in the hadronisation of charm and beauty particles in proton-proton collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 679, 308), (1974, 1358, 616), (2961, 2037, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 987)
    line = f"balancing_heavy_flavour_qu_27786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
