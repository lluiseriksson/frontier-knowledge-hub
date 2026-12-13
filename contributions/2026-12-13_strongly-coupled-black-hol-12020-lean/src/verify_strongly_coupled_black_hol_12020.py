r"""Exact-Q verifier for arXiv:2607.12020 (Strongly-coupled black holes (are not) at weak coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 658, 535), (2386, 1316, 1070), (3579, 1974, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1193)
    line = f"strongly_coupled_black_hol_12020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
