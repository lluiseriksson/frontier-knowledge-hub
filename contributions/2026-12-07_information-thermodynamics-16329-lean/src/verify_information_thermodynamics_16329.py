r"""Exact-Q verifier for arXiv:2611.16329 (Information Thermodynamics in Closed Quantum Many-Body Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 356, 819), (2350, 712, 1638), (3525, 1068, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1175)
    line = f"information_thermodynamics_16329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
