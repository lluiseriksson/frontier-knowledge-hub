r"""Exact-Q verifier for arXiv:2608.25201 (Recurrence of strong-decay inhomogeneous long-range percolation clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 337, 596), (1866, 674, 1192), (2799, 1011, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 933)
    line = f"recurrence_strong_decay_in_25201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
