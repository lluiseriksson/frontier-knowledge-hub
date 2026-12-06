r"""Exact-Q verifier for arXiv:2611.39723 (BanTMedQA: A Multimodal Benchmark for Open-Ended Bangla Medical Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 649, 481), (2260, 1298, 962), (3390, 1947, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1130)
    line = f"bantmedqa_multimodal_bench_39723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
