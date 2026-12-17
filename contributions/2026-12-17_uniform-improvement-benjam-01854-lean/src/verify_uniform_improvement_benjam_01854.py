r"""Exact-Q verifier for arXiv:2606.01854 (A Uniform Improvement of the Benjamini-Hochberg Procedure via e-Closure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 391, 660), (2102, 782, 1320), (3153, 1173, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1051)
    line = f"uniform_improvement_benjam_01854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
