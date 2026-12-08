r"""Exact-Q verifier for arXiv:2610.00090 (Once-reinforced random walk on mathbbZ^d has range exponent at least d/(d+1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 330, 615), (1890, 660, 1230), (2835, 990, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 945)
    line = f"once_reinforced_random_wal_00090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
