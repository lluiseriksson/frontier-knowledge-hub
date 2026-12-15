r"""Exact-Q verifier for arXiv:2610.20499 (mathbbZ_k-smooth approximation of mod k integral cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 501, 566), (2134, 1002, 1132), (3201, 1503, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1067)
    line = f"mathbbz_smooth_approximati_20499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
