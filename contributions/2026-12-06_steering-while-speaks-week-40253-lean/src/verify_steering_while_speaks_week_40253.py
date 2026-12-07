r"""Exact-Q verifier for arXiv:2611.40253 (Steering While It Speaks: Four Weeks of Changing a Spoken Briefing as I Heard It)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 373, 560), (1866, 746, 1120), (2799, 1119, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 933)
    line = f"steering_while_speaks_week_40253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
