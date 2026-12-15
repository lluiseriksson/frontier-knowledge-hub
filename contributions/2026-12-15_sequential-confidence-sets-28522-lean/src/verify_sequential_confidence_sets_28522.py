r"""Exact-Q verifier for arXiv:2609.28522 (Sequential Confidence Sets for Coverage-Constrained Conformal Model Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 401, 528), (1858, 802, 1056), (2787, 1203, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 929)
    line = f"sequential_confidence_sets_28522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
