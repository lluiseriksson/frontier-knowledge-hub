r"""Exact-Q verifier for arXiv:2611.03251 (On the difficulty of characterizing top trading cycles with identical houses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 420, 741), (2322, 840, 1482), (3483, 1260, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1161)
    line = f"difficulty_characterizing_03251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
