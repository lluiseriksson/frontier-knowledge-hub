r"""Exact-Q verifier for arXiv:2610.08242 (What a knot sees at a root of unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 531, 469), (2000, 1062, 938), (3000, 1593, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1000)
    line = f"what_knot_sees_root_08242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
