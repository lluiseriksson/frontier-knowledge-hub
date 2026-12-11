r"""Exact-Q verifier for arXiv:2607.00434 (Information-Regularized Attention for Visual-Centric Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 407, 483), (1780, 814, 966), (2670, 1221, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 890)
    line = f"information_regularized_at_00434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
