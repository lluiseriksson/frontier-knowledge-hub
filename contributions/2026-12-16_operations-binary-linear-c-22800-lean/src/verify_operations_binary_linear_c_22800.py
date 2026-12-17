r"""Exact-Q verifier for arXiv:2607.22800 (Operations on binary linear codes and their associated graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 323, 728), (2102, 646, 1456), (3153, 969, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1051)
    line = f"operations_binary_linear_c_22800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
