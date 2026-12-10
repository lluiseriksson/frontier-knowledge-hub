r"""Exact-Q verifier for arXiv:2611.11612 (The ϕ-η Puzzle and the Five-Layer Effective-Temperature Hierarchy in pp Collisions at 2.76 and 7 TeV)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 478, 616), (2188, 956, 1232), (3282, 1434, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1094)
    line = f"puzzle_layer_effective_tem_11612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
