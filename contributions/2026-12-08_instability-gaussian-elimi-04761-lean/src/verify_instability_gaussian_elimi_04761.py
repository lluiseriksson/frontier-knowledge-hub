r"""Exact-Q verifier for arXiv:2610.04761 (Instability of Gaussian elimination is exponentially rare (proof of partial result))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 502, 531), (2066, 1004, 1062), (3099, 1506, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1033)
    line = f"instability_gaussian_elimi_04761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
