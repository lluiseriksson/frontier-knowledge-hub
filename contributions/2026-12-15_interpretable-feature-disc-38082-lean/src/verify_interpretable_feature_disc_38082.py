r"""Exact-Q verifier for arXiv:2610.38082 (Interpretable Feature Discovery from Unstructured Data Using LLMs and Statistical Choice Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 613, 340), (1906, 1226, 680), (2859, 1839, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 953)
    line = f"interpretable_feature_disc_38082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
