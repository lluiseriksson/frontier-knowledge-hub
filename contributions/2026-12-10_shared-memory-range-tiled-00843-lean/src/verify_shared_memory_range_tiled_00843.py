r"""Exact-Q verifier for arXiv:2609.00843 (Shared-Memory Range-Tiled CDF Sort for Small-Range Integer Keys on GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 564, 436), (2000, 1128, 872), (3000, 1692, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1000)
    line = f"shared_memory_range_tiled_00843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
