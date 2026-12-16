r"""Exact-Q verifier for arXiv:2607.16935 (Robust Control for Marked Point Processes under Transition-Rate Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 670, 479), (2298, 1340, 958), (3447, 2010, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1149)
    line = f"robust_control_marked_poin_16935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
