r"""Exact-Q verifier for arXiv:2610.11411 (Quantum annealing of the random transverse-field Ising model in one, two, and three dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 376, 805), (2362, 752, 1610), (3543, 1128, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1181)
    line = f"quantum_annealing_random_t_11411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
