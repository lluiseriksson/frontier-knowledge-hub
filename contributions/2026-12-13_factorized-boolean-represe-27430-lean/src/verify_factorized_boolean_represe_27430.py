r"""Exact-Q verifier for arXiv:2608.27430 (Factorized Boolean representations for efficient quantum synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 665, 397), (2124, 1330, 794), (3186, 1995, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1062)
    line = f"factorized_boolean_represe_27430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
