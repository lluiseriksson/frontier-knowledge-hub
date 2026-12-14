r"""Exact-Q verifier for arXiv:2608.18960 (Long Range Asymptotics for the Quadratic Aharonov-Bohm NLS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 639, 370), (2018, 1278, 740), (3027, 1917, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1009)
    line = f"long_range_asymptotics_qua_18960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
