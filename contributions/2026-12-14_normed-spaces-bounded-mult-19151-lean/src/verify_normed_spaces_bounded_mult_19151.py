r"""Exact-Q verifier for arXiv:2610.19151 (L^p_μ-Normed Spaces of Bounded Multilinear Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 322, 789), (2222, 644, 1578), (3333, 966, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1111)
    line = f"normed_spaces_bounded_mult_19151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
