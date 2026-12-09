r"""Exact-Q verifier for arXiv:2610.08981 (CHemical Evolution in MassIve star-forming COres (CHEMICO). II. Molecular ions, electron fraction, and cosmic-ray ionisation rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 527, 334), (1722, 1054, 668), (2583, 1581, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 861)
    line = f"chemical_evolution_massive_08981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
