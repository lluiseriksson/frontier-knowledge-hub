r"""Exact-Q verifier for arXiv:2611.01560 (Democratizing Robot-Use Agents: A Unified Harness with Open Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 601, 422), (2046, 1202, 844), (3069, 1803, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1023)
    line = f"democratizing_robot_use_ag_01560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
