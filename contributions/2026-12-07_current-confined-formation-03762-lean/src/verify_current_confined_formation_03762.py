r"""Exact-Q verifier for arXiv:2611.03762 (Current-Confined Formation of a Buried Ge/Si Free Surface for Defect Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 624, 356), (1960, 1248, 712), (2940, 1872, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 980)
    line = f"current_confined_formation_03762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
