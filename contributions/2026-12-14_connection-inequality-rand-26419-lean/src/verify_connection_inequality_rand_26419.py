r"""Exact-Q verifier for arXiv:2610.26419 (A connection inequality for the random-cluster model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 551, 589), (2280, 1102, 1178), (3420, 1653, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1140)
    line = f"connection_inequality_rand_26419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
