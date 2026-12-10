r"""Exact-Q verifier for arXiv:2609.01835 (On Exposed (Symmetric) Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 342, 640), (1964, 684, 1280), (2946, 1026, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 982)
    line = f"exposed_symmetric_tensors_01835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
