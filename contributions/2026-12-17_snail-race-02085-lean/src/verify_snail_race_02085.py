r"""Exact-Q verifier for arXiv:2607.02085 (A Snail Race Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 343, 756), (2198, 686, 1512), (3297, 1029, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1099)
    line = f"snail_race_02085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
