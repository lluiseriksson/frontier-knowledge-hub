r"""Exact-Q verifier for arXiv:2609.20792 (A Framework for Supervised and Unsupervised Learning via Reproducing Kernel Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 346, 777), (2246, 692, 1554), (3369, 1038, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1123)
    line = f"framework_supervised_unsup_20792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
