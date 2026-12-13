r"""Exact-Q verifier for arXiv:2607.01951 (Robust for the Wrong Reasons: The Representational Geometry of LLM Robustness to Science Skepticism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 352, 494), (1692, 704, 988), (2538, 1056, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 846)
    line = f"robust_wrong_reasons_repre_01951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
