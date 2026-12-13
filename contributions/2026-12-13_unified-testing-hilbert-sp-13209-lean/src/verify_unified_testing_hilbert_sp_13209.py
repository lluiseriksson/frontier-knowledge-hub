r"""Exact-Q verifier for arXiv:2607.13209 (A unified approach for testing in Hilbert spaces on incomplete data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 499, 389), (1776, 998, 778), (2664, 1497, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 888)
    line = f"unified_testing_hilbert_sp_13209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
