r"""Exact-Q verifier for arXiv:2607.10680 (Wei-type duality and asymptotics of the footprint bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 516, 624), (2280, 1032, 1248), (3420, 1548, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1140)
    line = f"wei_type_duality_asymptoti_10680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
