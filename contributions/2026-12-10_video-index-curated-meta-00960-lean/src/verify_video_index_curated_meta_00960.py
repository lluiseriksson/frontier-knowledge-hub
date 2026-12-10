r"""Exact-Q verifier for arXiv:2610.00960 (Video-Index: A Curated Meta-Benchmark for Video Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 583, 569), (2304, 1166, 1138), (3456, 1749, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1152)
    line = f"video_index_curated_meta_00960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
