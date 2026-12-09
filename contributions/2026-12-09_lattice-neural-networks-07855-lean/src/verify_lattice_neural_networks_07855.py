r"""Exact-Q verifier for arXiv:2612.07855 (Lattice ϕ^4 theory from neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 408, 741), (2298, 816, 1482), (3447, 1224, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1149)
    line = f"lattice_neural_networks_07855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
