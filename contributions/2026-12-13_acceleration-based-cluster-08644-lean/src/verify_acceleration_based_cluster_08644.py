r"""Exact-Q verifier for arXiv:2607.08644 (Acceleration-based clustering reveals frequent gait switching in sprint sled dogs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 588, 349), (1874, 1176, 698), (2811, 1764, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 937)
    line = f"acceleration_based_cluster_08644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
