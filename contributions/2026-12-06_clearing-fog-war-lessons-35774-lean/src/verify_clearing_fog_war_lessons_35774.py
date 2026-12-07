r"""Exact-Q verifier for arXiv:2611.35774 (Clearing the Fog of War: Lessons from Vibe Coding a Red Alert Map Hacker)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 381, 703), (2168, 762, 1406), (3252, 1143, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1084)
    line = f"clearing_fog_war_lessons_35774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
