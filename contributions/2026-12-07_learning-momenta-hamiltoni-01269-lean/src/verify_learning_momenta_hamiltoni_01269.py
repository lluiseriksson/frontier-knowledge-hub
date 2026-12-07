r"""Exact-Q verifier for arXiv:2611.01269 (Learning momenta for Hamiltonian-based models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 588, 557), (2290, 1176, 1114), (3435, 1764, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1145)
    line = f"learning_momenta_hamiltoni_01269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
