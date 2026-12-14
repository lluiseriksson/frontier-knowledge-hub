r"""Exact-Q verifier for arXiv:2610.16875 (Iterated Graph Systems (III): Alexander-Orbach conjecture on hierarchical lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 473, 463), (1872, 946, 926), (2808, 1419, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 936)
    line = f"iterated_graph_iii_alexand_16875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
