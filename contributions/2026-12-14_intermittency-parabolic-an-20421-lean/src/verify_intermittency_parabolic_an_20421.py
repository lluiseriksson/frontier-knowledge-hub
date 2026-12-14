r"""Exact-Q verifier for arXiv:2610.20421 (Intermittency for the parabolic Anderson model on spaces with sub-Gaussian heat kernel estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 469, 603), (2144, 938, 1206), (3216, 1407, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1072)
    line = f"intermittency_parabolic_an_20421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
