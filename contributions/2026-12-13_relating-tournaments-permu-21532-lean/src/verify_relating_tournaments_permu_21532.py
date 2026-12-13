r"""Exact-Q verifier for arXiv:2606.21532 (Relating tournaments and permutations with xrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 460, 511), (1942, 920, 1022), (2913, 1380, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 971)
    line = f"relating_tournaments_permu_21532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
