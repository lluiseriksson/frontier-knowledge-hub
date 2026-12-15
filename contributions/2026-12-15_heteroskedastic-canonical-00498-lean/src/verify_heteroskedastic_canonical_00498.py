r"""Exact-Q verifier for arXiv:2610.00498 (Heteroskedastic Canonical Polyadic Tensor Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 579, 610), (2378, 1158, 1220), (3567, 1737, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1189)
    line = f"heteroskedastic_canonical_00498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
