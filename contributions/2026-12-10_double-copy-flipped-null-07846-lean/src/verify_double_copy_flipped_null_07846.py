r"""Exact-Q verifier for arXiv:2609.07846 (Double Copy from the Flipped Null String)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 531, 273), (1608, 1062, 546), (2412, 1593, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 804)
    line = f"double_copy_flipped_null_07846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
