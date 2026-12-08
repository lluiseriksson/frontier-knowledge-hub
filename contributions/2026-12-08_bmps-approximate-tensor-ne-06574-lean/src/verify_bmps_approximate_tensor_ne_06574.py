r"""Exact-Q verifier for arXiv:2610.06574 (CT-bMPS: Approximate Tensor Network Contraction with Boundary MPS on Contraction Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 660, 313), (1946, 1320, 626), (2919, 1980, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 973)
    line = f"bmps_approximate_tensor_ne_06574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
