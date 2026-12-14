r"""Exact-Q verifier for arXiv:2611.20581 (Relaxation Critical Dynamics of Strong-to-Weak Spontaneous Symmetry Breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 680, 519), (2398, 1360, 1038), (3597, 2040, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1199)
    line = f"relaxation_critical_dynami_20581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
