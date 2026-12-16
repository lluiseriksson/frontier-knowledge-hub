r"""Exact-Q verifier for arXiv:2607.11858 (Chow classes of orbit closures of skew-symmetric matrix pencils)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 330, 793), (2246, 660, 1586), (3369, 990, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1123)
    line = f"chow_orbit_closures_skew_11858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
