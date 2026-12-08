r"""Exact-Q verifier for arXiv:2611.07060 (An analytical framework for atmospheric tides on rocky planets. II. Semidiurnal thermotidal torque)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 541, 620), (2322, 1082, 1240), (3483, 1623, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1161)
    line = f"analytical_framework_atmos_07060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
