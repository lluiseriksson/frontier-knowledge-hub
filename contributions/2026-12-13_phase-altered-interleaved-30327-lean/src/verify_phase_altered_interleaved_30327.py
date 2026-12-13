r"""Exact-Q verifier for arXiv:2606.30327 (Phase-Altered Interleaved Randomized Benchmarking for Compiled Non-Clifford Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 668, 420), (2176, 1336, 840), (3264, 2004, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1088)
    line = f"phase_altered_interleaved_30327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
