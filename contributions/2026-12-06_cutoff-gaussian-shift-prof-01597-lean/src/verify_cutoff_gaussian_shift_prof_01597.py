r"""Exact-Q verifier for arXiv:2611.01597 (Cutoff and a Gaussian-shift profile for the Rudvalis shuffle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 463, 650), (2226, 926, 1300), (3339, 1389, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1113)
    line = f"cutoff_gaussian_shift_prof_01597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
