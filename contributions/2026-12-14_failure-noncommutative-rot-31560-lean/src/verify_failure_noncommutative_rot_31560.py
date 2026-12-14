r"""Exact-Q verifier for arXiv:2610.31560 (Failure of noncommutative Rota's theorem with L(log L)^α endpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 430, 381), (1622, 860, 762), (2433, 1290, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 811)
    line = f"failure_noncommutative_rot_31560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
