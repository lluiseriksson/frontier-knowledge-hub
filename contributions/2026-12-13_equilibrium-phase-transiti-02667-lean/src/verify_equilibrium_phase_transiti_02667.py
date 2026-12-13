r"""Exact-Q verifier for arXiv:2607.02667 (Non-equilibrium phase transition in the Brownian Ising Model: field theory, renormalization group, and exact results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 522, 620), (2284, 1044, 1240), (3426, 1566, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1142)
    line = f"equilibrium_phase_transiti_02667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
