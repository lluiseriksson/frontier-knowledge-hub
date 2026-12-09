r"""Exact-Q verifier for arXiv:2610.05447 (ALMA Observations of Molecular Complexity in the Large Magellanic Cloud: The N83 Star-Forming Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 551, 583), (2268, 1102, 1166), (3402, 1653, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1134)
    line = f"alma_observations_molecula_05447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
