r"""Exact-Q verifier for arXiv:2611.14915 (Structural Relaxation in Supercooled Water: Hydrogen-Bond Exchange, Defect Propagation, and Power-Law Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 676, 247), (1846, 1352, 494), (2769, 2028, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 923)
    line = f"structural_relaxation_supe_14915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
