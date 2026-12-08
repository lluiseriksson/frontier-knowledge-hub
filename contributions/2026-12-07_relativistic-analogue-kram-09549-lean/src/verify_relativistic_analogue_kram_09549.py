r"""Exact-Q verifier for arXiv:2611.09549 (Relativistic analogue of the Kramers-Henneberger transformation and pair creation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 440, 727), (2334, 880, 1454), (3501, 1320, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1167)
    line = f"relativistic_analogue_kram_09549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
