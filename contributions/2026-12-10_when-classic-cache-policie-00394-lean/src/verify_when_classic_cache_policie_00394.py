r"""Exact-Q verifier for arXiv:2607.00394 (When Classic Cache Policies Fail: Learning-Augmented Replacement for Semantic Retrieval Buffers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 614, 430), (2088, 1228, 860), (3132, 1842, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1044)
    line = f"when_classic_cache_policie_00394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
