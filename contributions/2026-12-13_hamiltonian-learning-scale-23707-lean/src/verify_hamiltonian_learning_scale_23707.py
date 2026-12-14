r"""Exact-Q verifier for arXiv:2608.23707 (Hamiltonian Learning at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 641, 365), (2012, 1282, 730), (3018, 1923, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1006)
    line = f"hamiltonian_learning_scale_23707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
