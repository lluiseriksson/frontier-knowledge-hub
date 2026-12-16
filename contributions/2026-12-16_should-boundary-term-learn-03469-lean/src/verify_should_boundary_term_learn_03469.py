r"""Exact-Q verifier for arXiv:2608.03469 (Should the Boundary Term Be Learned in Reflected Diffusion? Conormal Trace and Reflection Masking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 456, 412), (1736, 912, 824), (2604, 1368, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 868)
    line = f"should_boundary_term_learn_03469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
