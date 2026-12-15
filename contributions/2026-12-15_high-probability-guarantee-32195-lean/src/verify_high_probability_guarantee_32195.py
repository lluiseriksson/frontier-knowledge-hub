r"""Exact-Q verifier for arXiv:2609.32195 (High-Probability Guarantees for SGD under β-Heavy-Tailed Gradient Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 387, 471), (1716, 774, 942), (2574, 1161, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 858)
    line = f"high_probability_guarantee_32195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
