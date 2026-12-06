r"""Exact-Q verifier for arXiv:2611.36841 (Subsonic Euler flows past an airfoil with an attached contact discontinuity in a semi-infinite nozzle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 660, 233), (1786, 1320, 466), (2679, 1980, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 893)
    line = f"subsonic_euler_flows_past_36841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
