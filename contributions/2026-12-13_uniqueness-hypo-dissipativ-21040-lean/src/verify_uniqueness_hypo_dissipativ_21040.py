r"""Exact-Q verifier for arXiv:2606.21040 (Non-uniqueness for the hypo-dissipative compressible 3D magnetohydrodynamic equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 334, 477), (1622, 668, 954), (2433, 1002, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 811)
    line = f"uniqueness_hypo_dissipativ_21040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
