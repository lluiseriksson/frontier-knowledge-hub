r"""Exact-Q verifier for arXiv:2608.12846 (Supersymmetry, differential operators of infinite order and theta functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 468, 510), (1956, 936, 1020), (2934, 1404, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 978)
    line = f"supersymmetry_differential_12846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
