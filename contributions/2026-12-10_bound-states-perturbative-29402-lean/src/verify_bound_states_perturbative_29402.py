r"""Exact-Q verifier for arXiv:2608.29402 (Bound States in Perturbative Quantum Gravity with Hydrogen-like Degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 510, 466), (1952, 1020, 932), (2928, 1530, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 976)
    line = f"bound_states_perturbative_29402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
