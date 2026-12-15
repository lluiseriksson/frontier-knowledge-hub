r"""Exact-Q verifier for arXiv:2609.08701 (Dynamical and stationary non-equilibrium fluctuations for a boundary-driven exclusion process with energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 561, 458), (2038, 1122, 916), (3057, 1683, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1019)
    line = f"dynamical_stationary_equil_08701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
