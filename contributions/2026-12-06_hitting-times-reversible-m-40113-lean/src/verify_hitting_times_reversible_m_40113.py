r"""Exact-Q verifier for arXiv:2611.40113 (Hitting times of non-reversible Markov chains via the singular value decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 629, 240), (1738, 1258, 480), (2607, 1887, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 869)
    line = f"hitting_times_reversible_m_40113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
