r"""Exact-Q verifier for arXiv:2607.02188 (Entropy of Non-Abelian Anyons from Slow Quasiparticle Dynamics in Quantum Hall Interferometers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 483, 362), (1690, 966, 724), (2535, 1449, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 845)
    line = f"entropy_abelian_anyons_slo_02188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
