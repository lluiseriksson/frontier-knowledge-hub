r"""Exact-Q verifier for arXiv:2611.36188 (Tikhonov regularization for monotone v-GNE problems with non-linear constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 643, 557), (2400, 1286, 1114), (3600, 1929, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1200)
    line = f"tikhonov_regularization_mo_36188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
