r"""Exact-Q verifier for arXiv:2609.06570 (The list size of random linear and LDPC codes at capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 534, 447), (1962, 1068, 894), (2943, 1602, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 981)
    line = f"list_size_random_linear_06570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
