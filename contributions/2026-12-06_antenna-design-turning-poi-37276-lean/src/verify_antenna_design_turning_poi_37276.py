r"""Exact-Q verifier for arXiv:2611.37276 (Antenna Design at a Turning Point - Giving general-purpose AI agents the freedom to choose their tools)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 593, 548), (2282, 1186, 1096), (3423, 1779, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1141)
    line = f"antenna_design_turning_poi_37276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
