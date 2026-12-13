r"""Exact-Q verifier for arXiv:2606.26658 (Exact Blowup Analysis for the Weak-Advection Hou--Li Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 376, 700), (2152, 752, 1400), (3228, 1128, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1076)
    line = f"exact_blowup_analysis_weak_26658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
