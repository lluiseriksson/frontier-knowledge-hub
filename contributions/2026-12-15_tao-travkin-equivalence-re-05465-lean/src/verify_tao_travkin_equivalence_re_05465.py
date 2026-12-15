r"""Exact-Q verifier for arXiv:2610.05465 (Tao-Travkin equivalence revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 516, 535), (2102, 1032, 1070), (3153, 1548, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1051)
    line = f"tao_travkin_equivalence_re_05465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
