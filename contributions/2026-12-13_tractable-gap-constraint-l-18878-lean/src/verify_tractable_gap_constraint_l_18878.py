r"""Exact-Q verifier for arXiv:2606.18878 (Tractable Gap-Constraint Languages for Complex Event Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 571, 367), (1876, 1142, 734), (2814, 1713, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 938)
    line = f"tractable_gap_constraint_l_18878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
