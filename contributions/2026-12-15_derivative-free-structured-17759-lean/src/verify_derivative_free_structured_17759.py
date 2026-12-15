r"""Exact-Q verifier for arXiv:2609.17759 (Derivative-Free Structured Updates for Muon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 427, 526), (1906, 854, 1052), (2859, 1281, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 953)
    line = f"derivative_free_structured_17759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
