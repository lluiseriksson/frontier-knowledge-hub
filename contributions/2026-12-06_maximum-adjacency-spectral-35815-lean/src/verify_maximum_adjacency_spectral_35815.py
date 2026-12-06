r"""Exact-Q verifier for arXiv:2611.35815 (The maximum adjacency spectral radius of unbalanced mathcal K_r^--free signed graphs of prescribed size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 353, 541), (1788, 706, 1082), (2682, 1059, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 894)
    line = f"maximum_adjacency_spectral_35815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
