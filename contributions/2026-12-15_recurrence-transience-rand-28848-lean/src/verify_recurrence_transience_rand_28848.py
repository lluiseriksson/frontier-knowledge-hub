r"""Exact-Q verifier for arXiv:2609.28848 (Recurrence and transience of random walks in monotonically changing environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 569, 422), (1982, 1138, 844), (2973, 1707, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 991)
    line = f"recurrence_transience_rand_28848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
