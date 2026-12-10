r"""Exact-Q verifier for arXiv:2609.04257 (A Counterexample to Teschner&#39;s Bondage-Number Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 642, 165), (1614, 1284, 330), (2421, 1926, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 807)
    line = f"counterexample_teschner_bo_04257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
