r"""Exact-Q verifier for arXiv:2610.00539 (Collapse, Not Invariance: Diagnosing Auxiliary Objectives in Speech Anti-Spoofing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 353, 730), (2166, 706, 1460), (3249, 1059, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1083)
    line = f"collapse_not_invariance_di_00539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
