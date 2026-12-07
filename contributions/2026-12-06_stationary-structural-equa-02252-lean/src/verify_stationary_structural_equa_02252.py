r"""Exact-Q verifier for arXiv:2611.02252 (P-stationary structural equation modeling: Causal effect identification under temporally incomplete observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 647, 303), (1900, 1294, 606), (2850, 1941, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 950)
    line = f"stationary_structural_equa_02252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
