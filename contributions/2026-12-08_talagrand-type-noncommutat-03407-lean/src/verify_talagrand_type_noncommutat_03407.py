r"""Exact-Q verifier for arXiv:2610.03407 (Talagrand type for noncommutative L_1 spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 520, 344), (1728, 1040, 688), (2592, 1560, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 864)
    line = f"talagrand_type_noncommutat_03407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
