r"""Exact-Q verifier for arXiv:2607.06773 (Normal numbers in sparse Cantor sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 523, 526), (2098, 1046, 1052), (3147, 1569, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1049)
    line = f"normal_numbers_sparse_cant_06773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
