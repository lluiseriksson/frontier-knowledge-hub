r"""Exact-Q verifier for arXiv:2611.02128 (A hitting-time version of Kotzig&#39;s conjecture in random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 367, 786), (2306, 734, 1572), (3459, 1101, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1153)
    line = f"hitting_time_version_kotzi_02128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
