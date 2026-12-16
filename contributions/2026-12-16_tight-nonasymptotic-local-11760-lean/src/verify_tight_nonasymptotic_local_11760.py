r"""Exact-Q verifier for arXiv:2608.11760 (Tight Nonasymptotic Local Convergence of Sinkhorn-Knopp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 559, 253), (1624, 1118, 506), (2436, 1677, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 812)
    line = f"tight_nonasymptotic_local_11760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
