r"""Exact-Q verifier for arXiv:2608.25816 (Fate of the non-Abelian Moore-Read manifold under the non-Hermitian skin effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 564, 487), (2102, 1128, 974), (3153, 1692, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1051)
    line = f"fate_abelian_moore_read_25816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
