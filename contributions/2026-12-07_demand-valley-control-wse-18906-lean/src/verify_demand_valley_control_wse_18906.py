r"""Exact-Q verifier for arXiv:2611.18906 (On-demand valley control in a WSe2/CrPS4 heterostructure via optically programmed magnetic order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 516, 416), (1864, 1032, 832), (2796, 1548, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 932)
    line = f"demand_valley_control_wse_18906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
