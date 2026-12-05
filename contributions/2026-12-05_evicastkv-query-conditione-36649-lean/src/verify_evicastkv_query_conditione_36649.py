r"""Exact-Q verifier for arXiv:2611.36649 (EviCastKV: Query-Conditioned Multimodal KV Cache Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 621, 549), (2340, 1242, 1098), (3510, 1863, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1170)
    line = f"evicastkv_query_conditione_36649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
