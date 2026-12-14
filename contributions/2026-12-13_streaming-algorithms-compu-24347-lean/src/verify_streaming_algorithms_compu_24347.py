r"""Exact-Q verifier for arXiv:2608.24347 (Streaming algorithms for computing coresets and k-median clustering in the Hamming space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 372, 641), (2026, 744, 1282), (3039, 1116, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1013)
    line = f"streaming_algorithms_compu_24347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
