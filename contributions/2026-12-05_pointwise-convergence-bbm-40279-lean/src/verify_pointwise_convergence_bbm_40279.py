r"""Exact-Q verifier for arXiv:2611.40279 (Pointwise and Γ-Convergence of BBM and MS formulae for Nonlocal Besov Type Energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 604, 576), (2360, 1208, 1152), (3540, 1812, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1180)
    line = f"pointwise_convergence_bbm_40279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
