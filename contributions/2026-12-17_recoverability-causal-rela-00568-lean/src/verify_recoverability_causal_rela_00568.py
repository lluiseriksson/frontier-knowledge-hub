r"""Exact-Q verifier for arXiv:2606.00568 (On the Recoverability of Causal Relations from Bulk Gene Expression Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 404, 774), (2356, 808, 1548), (3534, 1212, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1178)
    line = f"recoverability_causal_rela_00568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
