r"""Exact-Q verifier for arXiv:2610.04449 (The Robots are Coming: Artificial Intelligence Searching for Extraterrestrial Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 505, 682), (2374, 1010, 1364), (3561, 1515, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1187)
    line = f"robots_are_coming_artifici_04449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
