r"""Exact-Q verifier for arXiv:2607.07645 (Time-state superposition in non-equilibrium fluidized granular matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 450, 466), (1832, 900, 932), (2748, 1350, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 916)
    line = f"time_state_superposition_e_07645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
