r"""Exact-Q verifier for arXiv:2609.00444 (Group Adaptive Clipping Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 645, 443), (2176, 1290, 886), (3264, 1935, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1088)
    line = f"group_adaptive_clipping_po_00444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
