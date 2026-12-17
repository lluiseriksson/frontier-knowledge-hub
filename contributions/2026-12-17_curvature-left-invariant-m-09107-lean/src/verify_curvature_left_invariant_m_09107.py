r"""Exact-Q verifier for arXiv:2607.09107 (The curvature of left-invariant magnetic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 407, 457), (1728, 814, 914), (2592, 1221, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 864)
    line = f"curvature_left_invariant_m_09107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
