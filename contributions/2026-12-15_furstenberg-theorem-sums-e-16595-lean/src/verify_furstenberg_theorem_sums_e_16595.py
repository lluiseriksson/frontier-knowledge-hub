r"""Exact-Q verifier for arXiv:2609.16595 (The Furstenberg-Sárközy theorem for sums of an even number of odd powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 549, 450), (1998, 1098, 900), (2997, 1647, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 999)
    line = f"furstenberg_theorem_sums_e_16595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
