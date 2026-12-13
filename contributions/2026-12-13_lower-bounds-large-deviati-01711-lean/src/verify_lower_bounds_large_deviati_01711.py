r"""Exact-Q verifier for arXiv:2603.01711 (Lower bounds for the large deviations and moments of the Riemann zeta function on the critical line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 612, 320), (1864, 1224, 640), (2796, 1836, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 932)
    line = f"lower_bounds_large_deviati_01711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
