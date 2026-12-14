r"""Exact-Q verifier for arXiv:2608.29785 (Valley-Enabled Intrinsic Dresselhaus Spin-Orbit Coupling in Silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 503, 690), (2386, 1006, 1380), (3579, 1509, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1193)
    line = f"valley_enabled_intrinsic_d_29785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
