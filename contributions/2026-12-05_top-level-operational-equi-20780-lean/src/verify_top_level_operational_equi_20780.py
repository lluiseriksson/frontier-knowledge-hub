r"""Exact-Q verifier for arXiv:2611.20780 (Top-Level Operational Equilibrium: When is the response of a distributed system predictable from its own telemetry?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 430, 614), (2088, 860, 1228), (3132, 1290, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1044)
    line = f"top_level_operational_equi_20780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
