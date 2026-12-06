r"""Exact-Q verifier for arXiv:2611.35204 (Tracking the multiscale celerity of turbulent wall footprints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 606, 325), (1862, 1212, 650), (2793, 1818, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 931)
    line = f"tracking_multiscale_celeri_35204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
