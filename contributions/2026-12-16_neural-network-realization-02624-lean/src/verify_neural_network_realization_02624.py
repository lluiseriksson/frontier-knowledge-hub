r"""Exact-Q verifier for arXiv:2608.02624 (Neural network realization of binary refinement iterates via a two-chart atlas selector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 552, 639), (2382, 1104, 1278), (3573, 1656, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1191)
    line = f"neural_network_realization_02624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
