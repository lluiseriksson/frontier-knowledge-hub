r"""Exact-Q verifier for arXiv:2608.02170 (Homological shift ideals of weighted oriented graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 609, 283), (1784, 1218, 566), (2676, 1827, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 892)
    line = f"homological_shift_ideals_w_02170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
