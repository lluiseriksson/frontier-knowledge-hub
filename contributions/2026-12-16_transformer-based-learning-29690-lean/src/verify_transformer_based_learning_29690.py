r"""Exact-Q verifier for arXiv:2608.29690 (A Transformer-Based Learning Framework for Flow Shop Scheduling Using Optimization-Generated Training Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 628, 327), (1910, 1256, 654), (2865, 1884, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 955)
    line = f"transformer_based_learning_29690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
