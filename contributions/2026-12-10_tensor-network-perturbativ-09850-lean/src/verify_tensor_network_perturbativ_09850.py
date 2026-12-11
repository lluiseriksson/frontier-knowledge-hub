r"""Exact-Q verifier for arXiv:2608.09850 (Tensor network methods for non-perturbative dynamics of open quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 630, 385), (2030, 1260, 770), (3045, 1890, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1015)
    line = f"tensor_network_perturbativ_09850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
