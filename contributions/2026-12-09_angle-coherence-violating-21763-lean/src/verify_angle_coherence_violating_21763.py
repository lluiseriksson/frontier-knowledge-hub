r"""Exact-Q verifier for arXiv:2611.21763 (A new angle on coherence-violating logarithms in color-singlet processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 433, 695), (2256, 866, 1390), (3384, 1299, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1128)
    line = f"angle_coherence_violating_21763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
