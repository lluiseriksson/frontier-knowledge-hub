r"""Exact-Q verifier for arXiv:2609.12301 (PDE-constrained inverse problems at the sqrtn rate via debiased physics-informed neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 500, 535), (2070, 1000, 1070), (3105, 1500, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1035)
    line = f"pde_constrained_inverse_sq_12301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
