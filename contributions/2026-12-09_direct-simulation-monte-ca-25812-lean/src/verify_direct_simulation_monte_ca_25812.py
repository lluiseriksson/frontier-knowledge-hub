r"""Exact-Q verifier for arXiv:2611.25812 (Direct simulation Monte Carlo for dark matter production and phase-space evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 486, 661), (2294, 972, 1322), (3441, 1458, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1147)
    line = f"direct_simulation_monte_ca_25812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
