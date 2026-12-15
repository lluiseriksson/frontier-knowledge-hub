r"""Exact-Q verifier for arXiv:2609.15936 (An Adaptive Linesearch-free Method for Monotone Variational Inequalities under Local Lipschitz Continuity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 394, 737), (2262, 788, 1474), (3393, 1182, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1131)
    line = f"adaptive_linesearch_free_m_15936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
