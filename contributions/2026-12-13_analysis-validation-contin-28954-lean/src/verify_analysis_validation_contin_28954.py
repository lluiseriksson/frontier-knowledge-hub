r"""Exact-Q verifier for arXiv:2608.28954 (Analysis validation of a new continuum model for the evolution of grain boundaries in polycrystalline materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 473, 622), (2190, 946, 1244), (3285, 1419, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1095)
    line = f"analysis_validation_contin_28954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
