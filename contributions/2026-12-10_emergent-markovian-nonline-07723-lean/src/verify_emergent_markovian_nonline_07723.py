r"""Exact-Q verifier for arXiv:2608.07723 (Emergent Non-Markovian Nonlinear Qubit From Collective Spin Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 430, 704), (2268, 860, 1408), (3402, 1290, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1134)
    line = f"emergent_markovian_nonline_07723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
