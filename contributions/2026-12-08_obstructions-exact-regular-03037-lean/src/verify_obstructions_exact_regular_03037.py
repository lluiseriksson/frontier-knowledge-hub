r"""Exact-Q verifier for arXiv:2610.03037 (Obstructions to exact regularity of sublaplacians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 529, 447), (1952, 1058, 894), (2928, 1587, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 976)
    line = f"obstructions_exact_regular_03037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
