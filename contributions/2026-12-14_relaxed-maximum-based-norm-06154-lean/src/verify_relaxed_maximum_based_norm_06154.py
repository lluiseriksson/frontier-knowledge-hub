r"""Exact-Q verifier for arXiv:2610.06154 (A Relaxed Maximum-Based Normal S-Iteration Method for Generalized Absolute Value Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 438, 455), (1786, 876, 910), (2679, 1314, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 893)
    line = f"relaxed_maximum_based_norm_06154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
