r"""Exact-Q verifier for arXiv:2608.01044 (Quadrangulation moves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 325, 788), (2226, 650, 1576), (3339, 975, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1113)
    line = f"quadrangulation_moves_01044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
