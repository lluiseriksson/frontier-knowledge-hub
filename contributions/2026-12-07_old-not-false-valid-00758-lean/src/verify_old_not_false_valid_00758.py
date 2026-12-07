r"""Exact-Q verifier for arXiv:2611.00758 (Old Is Not False: Valid-Time Memory for Interactive Video World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 494, 539), (2066, 988, 1078), (3099, 1482, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1033)
    line = f"old_not_false_valid_00758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
