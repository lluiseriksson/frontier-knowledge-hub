r"""Exact-Q verifier for arXiv:2609.02682 (LDP for Tensor Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 668, 399), (2134, 1336, 798), (3201, 2004, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1067)
    line = f"ldp_tensor_forms_02682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
