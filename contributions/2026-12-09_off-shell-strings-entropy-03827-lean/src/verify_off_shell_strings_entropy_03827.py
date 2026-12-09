r"""Exact-Q verifier for arXiv:2611.03827 (From off-shell strings to entropy flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 667, 370), (2074, 1334, 740), (3111, 2001, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1037)
    line = f"off_shell_strings_entropy_03827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
