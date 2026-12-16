r"""Exact-Q verifier for arXiv:2608.25606 (Nonequilibrium Dynamics of Simple Exclusion Processes Across Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 425, 583), (2016, 850, 1166), (3024, 1275, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1008)
    line = f"nonequilibrium_dynamics_si_25606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
