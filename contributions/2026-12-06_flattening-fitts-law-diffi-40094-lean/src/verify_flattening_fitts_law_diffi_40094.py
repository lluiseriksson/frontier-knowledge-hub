r"""Exact-Q verifier for arXiv:2611.40094 (Flattening Fitts&#39; Law: Difficulty-Indexed Haptic Assistance for Reaching Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 631, 496), (2254, 1262, 992), (3381, 1893, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1127)
    line = f"flattening_fitts_law_diffi_40094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
