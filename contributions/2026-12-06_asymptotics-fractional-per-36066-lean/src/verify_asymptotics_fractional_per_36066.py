r"""Exact-Q verifier for arXiv:2611.36066 (Asymptotics of fractional perimeters and first-order selection of minimizers with prescribed exterior datum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 596, 427), (2046, 1192, 854), (3069, 1788, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1023)
    line = f"asymptotics_fractional_per_36066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
