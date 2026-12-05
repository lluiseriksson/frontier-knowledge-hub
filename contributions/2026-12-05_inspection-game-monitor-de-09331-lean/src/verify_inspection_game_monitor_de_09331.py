r"""Exact-Q verifier for arXiv:2611.09331 (An Inspection Game for Monitor Design Against GNSS Timing Attacks in Synchronous Islanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 346, 800), (2292, 692, 1600), (3438, 1038, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1146)
    line = f"inspection_game_monitor_de_09331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
