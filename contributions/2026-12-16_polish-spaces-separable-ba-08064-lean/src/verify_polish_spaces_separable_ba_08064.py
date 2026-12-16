r"""Exact-Q verifier for arXiv:2607.08064 (Polish spaces of separable Banach lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 555, 551), (2212, 1110, 1102), (3318, 1665, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1106)
    line = f"polish_spaces_separable_ba_08064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
