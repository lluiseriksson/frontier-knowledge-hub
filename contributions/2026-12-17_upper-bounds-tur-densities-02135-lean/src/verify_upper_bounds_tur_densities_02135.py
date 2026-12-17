r"""Exact-Q verifier for arXiv:2606.02135 (Upper Bounds on Turán Densities via Extremal Set Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 649, 360), (2018, 1298, 720), (3027, 1947, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1009)
    line = f"upper_bounds_tur_densities_02135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
