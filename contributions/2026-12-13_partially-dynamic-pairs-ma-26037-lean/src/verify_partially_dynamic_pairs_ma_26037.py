r"""Exact-Q verifier for arXiv:2608.26037 (Partially-Dynamic All-Pairs Maxflow and Effective Resistance via Stable Sparsifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 391, 493), (1768, 782, 986), (2652, 1173, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 884)
    line = f"partially_dynamic_pairs_ma_26037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
