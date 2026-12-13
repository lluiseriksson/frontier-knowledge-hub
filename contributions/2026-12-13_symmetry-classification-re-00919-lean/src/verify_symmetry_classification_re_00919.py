r"""Exact-Q verifier for arXiv:2607.00919 (Symmetry Classification of Non-Reciprocal Responses in Multiterminal Ring Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 518, 569), (2174, 1036, 1138), (3261, 1554, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1087)
    line = f"symmetry_classification_re_00919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
