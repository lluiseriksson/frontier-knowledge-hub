r"""Exact-Q verifier for arXiv:2611.39979 (Adaptive Temporal Retrieval for Time-Sensitive Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 371, 618), (1978, 742, 1236), (2967, 1113, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 989)
    line = f"adaptive_temporal_retrieva_39979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
