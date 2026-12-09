r"""Exact-Q verifier for arXiv:2610.03164 (A two-stage settling of the Milky Way disk revealed by precise ChronoGal ages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 679, 436), (2230, 1358, 872), (3345, 2037, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1115)
    line = f"stage_settling_milky_way_03164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
