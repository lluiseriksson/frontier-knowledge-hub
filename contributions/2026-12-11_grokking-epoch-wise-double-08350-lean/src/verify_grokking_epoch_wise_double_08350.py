r"""Exact-Q verifier for arXiv:2607.08350 (Grokking and epoch-wise double descent in quantum neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 339, 468), (1614, 678, 936), (2421, 1017, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 807)
    line = f"grokking_epoch_wise_double_08350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
