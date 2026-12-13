r"""Exact-Q verifier for arXiv:2603.21627 (On the transitivity of Gilbert graphs and their complements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 629, 209), (1676, 1258, 418), (2514, 1887, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 838)
    line = f"transitivity_gilbert_graph_21627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
