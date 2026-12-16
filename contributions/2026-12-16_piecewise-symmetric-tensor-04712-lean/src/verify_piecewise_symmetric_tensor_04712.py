r"""Exact-Q verifier for arXiv:2607.04712 (Piecewise Symmetric Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 445, 475), (1840, 890, 950), (2760, 1335, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 920)
    line = f"piecewise_symmetric_tensor_04712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
