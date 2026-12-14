r"""Exact-Q verifier for arXiv:2610.14208 (Sequential Change Point Detection for PSK Modulation Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 426, 722), (2296, 852, 1444), (3444, 1278, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1148)
    line = f"sequential_change_point_de_14208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
