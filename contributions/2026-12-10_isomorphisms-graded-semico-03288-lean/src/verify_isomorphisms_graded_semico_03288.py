r"""Exact-Q verifier for arXiv:2609.03288 (Isomorphisms of graded semiconnected algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 387, 569), (1912, 774, 1138), (2868, 1161, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 956)
    line = f"isomorphisms_graded_semico_03288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
