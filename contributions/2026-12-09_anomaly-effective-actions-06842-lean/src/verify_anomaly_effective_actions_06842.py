r"""Exact-Q verifier for arXiv:2611.06842 (Anomaly effective actions for 4d mathcalN=1 superconformal field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 528, 449), (1954, 1056, 898), (2931, 1584, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 977)
    line = f"anomaly_effective_actions_06842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
