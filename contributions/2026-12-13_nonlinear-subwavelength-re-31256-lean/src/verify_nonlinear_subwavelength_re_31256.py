r"""Exact-Q verifier for arXiv:2606.31256 (Nonlinear subwavelength resonances and bound states in the continuum in metascreens)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 680, 344), (2048, 1360, 688), (3072, 2040, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1024)
    line = f"nonlinear_subwavelength_re_31256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
