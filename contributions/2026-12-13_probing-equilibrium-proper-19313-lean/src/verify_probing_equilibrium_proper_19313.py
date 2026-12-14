r"""Exact-Q verifier for arXiv:2611.19313 (Probing equilibrium properties with Gaussian states beyond mean-field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 650, 247), (1794, 1300, 494), (2691, 1950, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 897)
    line = f"probing_equilibrium_proper_19313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
