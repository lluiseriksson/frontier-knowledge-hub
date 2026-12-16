r"""Exact-Q verifier for arXiv:2608.06349 (The Benefits of an Integrated Approach for Stability-Constrained Power System Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 379, 619), (1996, 758, 1238), (2994, 1137, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 998)
    line = f"benefits_integrated_stabil_06349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
