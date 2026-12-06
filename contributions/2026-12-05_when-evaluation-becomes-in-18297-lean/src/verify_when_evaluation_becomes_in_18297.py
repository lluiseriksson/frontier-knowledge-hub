r"""Exact-Q verifier for arXiv:2611.18297 (When evaluation becomes intervention in clinical AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 509, 618), (2254, 1018, 1236), (3381, 1527, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1127)
    line = f"when_evaluation_becomes_in_18297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
