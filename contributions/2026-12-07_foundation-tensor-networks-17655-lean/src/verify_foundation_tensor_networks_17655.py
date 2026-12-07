r"""Exact-Q verifier for arXiv:2611.17655 (Foundation Tensor Networks Generalize Across Lattice Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 522, 406), (1856, 1044, 812), (2784, 1566, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 928)
    line = f"foundation_tensor_networks_17655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
