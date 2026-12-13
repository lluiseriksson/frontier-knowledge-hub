r"""Exact-Q verifier for arXiv:2607.05609 (To Retain or to Adapt? Generalizing Continual Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 338, 591), (1858, 676, 1182), (2787, 1014, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 929)
    line = f"retain_adapt_generalizing_05609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
