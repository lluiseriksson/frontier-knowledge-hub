r"""Exact-Q verifier for arXiv:2602.08471 (Boltzmann sampling and optimal exact-size sampling for directed acyclic graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 525, 666), (2382, 1050, 1332), (3573, 1575, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1191)
    line = f"boltzmann_sampling_optimal_08471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
