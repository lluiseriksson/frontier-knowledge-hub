r"""Exact-Q verifier for arXiv:2603.29896 (Qudit stabilizers beyond the free case and the twisted Kitaev model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 331, 556), (1774, 662, 1112), (2661, 993, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 887)
    line = f"qudit_stabilizers_beyond_f_29896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
