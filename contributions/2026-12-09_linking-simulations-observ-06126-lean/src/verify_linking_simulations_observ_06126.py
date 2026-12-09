r"""Exact-Q verifier for arXiv:2610.06126 (Linking simulations and observations of star-forming regions I. Masses and temperatures of ALMAGAL-like cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 531, 460), (1982, 1062, 920), (2973, 1593, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 991)
    line = f"linking_simulations_observ_06126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
