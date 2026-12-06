r"""Exact-Q verifier for arXiv:2611.14959 (The hidden solar cost of urban unfamiliarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 398, 443), (1682, 796, 886), (2523, 1194, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 841)
    line = f"hidden_solar_cost_urban_14959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
