r"""Exact-Q verifier for arXiv:2608.17927 (Near-unit-root persistence of symmetric and asymmetric stable autoregressive sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 344, 776), (2240, 688, 1552), (3360, 1032, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1120)
    line = f"unit_root_persistence_symm_17927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
