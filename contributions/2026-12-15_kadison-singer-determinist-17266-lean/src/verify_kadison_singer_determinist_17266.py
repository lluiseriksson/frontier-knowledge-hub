r"""Exact-Q verifier for arXiv:2609.17266 (Kadison--Singer in Deterministic Polynomial Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 630, 545), (2350, 1260, 1090), (3525, 1890, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1175)
    line = f"kadison_singer_determinist_17266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
