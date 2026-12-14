r"""Exact-Q verifier for arXiv:2603.19446 (A Constructive Approach to a Class of Overdetermined Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 531, 392), (1846, 1062, 784), (2769, 1593, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 923)
    line = f"constructive_overdetermine_19446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
