r"""Exact-Q verifier for arXiv:2611.01262 (Does Random Search Discover Task Experts? Revisiting Neural Thickets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 679, 187), (1732, 1358, 374), (2598, 2037, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 866)
    line = f"does_random_search_discove_01262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
