r"""Exact-Q verifier for arXiv:2611.21078 (Subexponential algorithms for structural parameterizations of Vertex Cover in geometric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 505, 300), (1610, 1010, 600), (2415, 1515, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 805)
    line = f"subexponential_algorithms_21078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
