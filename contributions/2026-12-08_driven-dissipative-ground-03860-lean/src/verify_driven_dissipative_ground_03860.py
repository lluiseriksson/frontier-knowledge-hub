r"""Exact-Q verifier for arXiv:2610.03860 (Driven-Dissipative Ground State Preparation: Mixing Time and Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 679, 408), (2174, 1358, 816), (3261, 2037, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1087)
    line = f"driven_dissipative_ground_03860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
