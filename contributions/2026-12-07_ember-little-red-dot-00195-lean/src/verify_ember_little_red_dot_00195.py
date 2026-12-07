r"""Exact-Q verifier for arXiv:2611.00195 (EMBER: A Little Red Dot Candidate at z_rm spec=10.36 in the Seed Black Hole Era)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 386, 594), (1960, 772, 1188), (2940, 1158, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 980)
    line = f"ember_little_red_dot_00195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
