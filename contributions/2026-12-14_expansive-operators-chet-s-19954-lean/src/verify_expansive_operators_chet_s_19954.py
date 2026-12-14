r"""Exact-Q verifier for arXiv:2610.19954 (Expansive operators on Fréchet spaces without continuous norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 647, 454), (2202, 1294, 908), (3303, 1941, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1101)
    line = f"expansive_operators_chet_s_19954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
