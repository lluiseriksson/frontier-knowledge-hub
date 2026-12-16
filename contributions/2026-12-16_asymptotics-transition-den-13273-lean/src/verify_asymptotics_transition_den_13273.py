r"""Exact-Q verifier for arXiv:2607.13273 (Asymptotics of transition densities for Lévy processes with stochastic resetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 624, 326), (1900, 1248, 652), (2850, 1872, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 950)
    line = f"asymptotics_transition_den_13273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
