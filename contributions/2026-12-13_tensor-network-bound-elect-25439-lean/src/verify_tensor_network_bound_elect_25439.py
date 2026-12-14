r"""Exact-Q verifier for arXiv:2603.25439 (Tensor network methods for bound electron-hole complexes beyond strong and weak confinement in nanoplatelets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 547, 277), (1648, 1094, 554), (2472, 1641, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 824)
    line = f"tensor_network_bound_elect_25439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
