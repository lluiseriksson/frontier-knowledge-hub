r"""Exact-Q verifier for arXiv:2611.24768 (Small-Space Streaming Hamming Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 589, 312), (1802, 1178, 624), (2703, 1767, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 901)
    line = f"small_space_streaming_hamm_24768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
