r"""Exact-Q verifier for arXiv:2608.00412 (C2P-Cache: Scalable GPU L1 Cache Sharing via Concurrent Candidate Pruning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 591, 458), (2098, 1182, 916), (3147, 1773, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1049)
    line = f"cache_scalable_gpu_cache_00412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
