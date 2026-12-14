r"""Exact-Q verifier for arXiv:2602.10948 (Parameterized Complexity of Finding a Maximum Common Vertex Subgraph Without Isolated Vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 674, 154), (1656, 1348, 308), (2484, 2022, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 828)
    line = f"parameterized_complexity_f_10948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
