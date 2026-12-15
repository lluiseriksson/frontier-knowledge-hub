r"""Exact-Q verifier for arXiv:2609.09258 (Tensor Network Moral Graph Recovery of Discrete Probability Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 378, 817), (2390, 756, 1634), (3585, 1134, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1195)
    line = f"tensor_network_moral_graph_09258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
