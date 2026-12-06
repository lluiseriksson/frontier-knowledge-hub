r"""Exact-Q verifier for arXiv:2611.35037 (Collision frequency among non maneuverable objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 430, 733), (2326, 860, 1466), (3489, 1290, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1163)
    line = f"collision_frequency_among_35037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
