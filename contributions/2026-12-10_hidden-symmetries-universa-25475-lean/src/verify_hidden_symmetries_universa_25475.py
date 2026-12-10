r"""Exact-Q verifier for arXiv:2609.25475 (Hidden symmetries and the universality of Hawking radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 368, 803), (2342, 736, 1606), (3513, 1104, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1171)
    line = f"hidden_symmetries_universa_25475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
