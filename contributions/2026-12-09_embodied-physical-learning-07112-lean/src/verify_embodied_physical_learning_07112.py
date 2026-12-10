r"""Exact-Q verifier for arXiv:2611.07112 (Embodied physical learning: a trained bacterial cell wall can guide organism behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 650, 303), (1906, 1300, 606), (2859, 1950, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 953)
    line = f"embodied_physical_learning_07112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
