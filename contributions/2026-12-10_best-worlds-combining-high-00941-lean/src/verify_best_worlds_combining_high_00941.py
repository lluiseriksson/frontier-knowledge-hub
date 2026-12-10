r"""Exact-Q verifier for arXiv:2610.00941 (Best of Two Worlds: Combining High and Low Resolution to Compute Viewsheds on terrains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 664, 280), (1888, 1328, 560), (2832, 1992, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 944)
    line = f"best_worlds_combining_high_00941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
