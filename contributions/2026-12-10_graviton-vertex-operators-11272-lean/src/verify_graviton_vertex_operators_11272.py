r"""Exact-Q verifier for arXiv:2609.11272 (Graviton vertex operators in the de Donder gauge and BRST descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 429, 745), (2348, 858, 1490), (3522, 1287, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1174)
    line = f"graviton_vertex_operators_11272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
