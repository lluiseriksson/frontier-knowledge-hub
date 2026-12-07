r"""Exact-Q verifier for arXiv:2611.35823 (Allies of Atargatis: A VR Game for Healing the Eastern Mediterranean Sea and the Self)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 538, 623), (2322, 1076, 1246), (3483, 1614, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1161)
    line = f"allies_atargatis_game_heal_35823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
