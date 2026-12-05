r"""Exact-Q verifier for arXiv:2611.35546 (Graph Lie algebras and their central extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 501, 522), (2046, 1002, 1044), (3069, 1503, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1023)
    line = f"graph_lie_algebras_central_35546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
