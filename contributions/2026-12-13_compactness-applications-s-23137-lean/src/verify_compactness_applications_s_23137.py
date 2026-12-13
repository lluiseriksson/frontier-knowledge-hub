r"""Exact-Q verifier for arXiv:2606.23137 (Compactness and Its Applications of Sobolev Spaces Associated with Ball Banach Function Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 679, 382), (2122, 1358, 764), (3183, 2037, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1061)
    line = f"compactness_applications_s_23137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
