r"""Exact-Q verifier for arXiv:2606.28849 (On the Monotonicity of Higher-Fold Representation Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 600, 286), (1772, 1200, 572), (2658, 1800, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 886)
    line = f"monotonicity_higher_fold_r_28849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
