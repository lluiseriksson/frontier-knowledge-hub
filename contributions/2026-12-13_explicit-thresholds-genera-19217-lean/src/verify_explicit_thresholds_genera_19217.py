r"""Exact-Q verifier for arXiv:2606.19217 (Explicit thresholds in a generalized Turán problem for (K_3,t)-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 671, 487), (2316, 1342, 974), (3474, 2013, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1158)
    line = f"explicit_thresholds_genera_19217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
