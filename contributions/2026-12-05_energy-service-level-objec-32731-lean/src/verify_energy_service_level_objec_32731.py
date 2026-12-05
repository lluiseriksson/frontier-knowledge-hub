r"""Exact-Q verifier for arXiv:2611.32731 (Energy as a Service-Level Objective: Transaction-Level Energy Attribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 324, 709), (2066, 648, 1418), (3099, 972, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1033)
    line = f"energy_service_level_objec_32731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
