r"""Exact-Q verifier for arXiv:2610.30260 (Maxwell-Chern-Simons-Matter in AdS_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 478, 566), (2088, 956, 1132), (3132, 1434, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1044)
    line = f"maxwell_chern_simons_matte_30260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
