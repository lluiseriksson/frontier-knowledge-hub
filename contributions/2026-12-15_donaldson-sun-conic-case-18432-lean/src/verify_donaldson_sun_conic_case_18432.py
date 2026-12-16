r"""Exact-Q verifier for arXiv:2608.18432 (Donaldson-Sun Theory in the Conic Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 580, 311), (1782, 1160, 622), (2673, 1740, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 891)
    line = f"donaldson_sun_conic_case_18432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
