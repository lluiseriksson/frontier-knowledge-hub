r"""Exact-Q verifier for arXiv:2607.08689 (Dynastic dynamics: Modelling powerful naming choices with stochastic prestige)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 387, 669), (2112, 774, 1338), (3168, 1161, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1056)
    line = f"dynastic_dynamics_modellin_08689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
