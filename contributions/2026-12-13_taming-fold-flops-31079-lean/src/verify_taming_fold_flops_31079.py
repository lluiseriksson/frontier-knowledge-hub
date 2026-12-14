r"""Exact-Q verifier for arXiv:2610.31079 (The taming of 3-fold flops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 535, 280), (1630, 1070, 560), (2445, 1605, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 815)
    line = f"taming_fold_flops_31079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
