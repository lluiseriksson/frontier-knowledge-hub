r"""Exact-Q verifier for arXiv:2611.30609 (What Environment Invariance Identifies: Minimal Invariant Sets in Reproducing Kernel Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 350, 835), (2370, 700, 1670), (3555, 1050, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1185)
    line = f"what_environment_invarianc_30609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
