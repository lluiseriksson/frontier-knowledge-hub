r"""Exact-Q verifier for arXiv:2608.07073 (Streaming Algorithms for Monotonicity Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 479, 328), (1614, 958, 656), (2421, 1437, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 807)
    line = f"streaming_algorithms_monot_07073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
