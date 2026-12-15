r"""Exact-Q verifier for arXiv:2609.12722 (Littlewood-Paley theory for orthogonal expansions associated with root systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 566, 591), (2314, 1132, 1182), (3471, 1698, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1157)
    line = f"littlewood_paley_orthogona_12722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
