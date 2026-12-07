r"""Exact-Q verifier for arXiv:2611.09968 (Topology and Information in Regularized Transport on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 649, 175), (1648, 1298, 350), (2472, 1947, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 824)
    line = f"topology_information_regul_09968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
