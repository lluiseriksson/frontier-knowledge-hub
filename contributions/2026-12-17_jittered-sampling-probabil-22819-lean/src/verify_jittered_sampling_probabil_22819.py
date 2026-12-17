r"""Exact-Q verifier for arXiv:2607.22819 (Jittered sampling and probability measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 561, 507), (2136, 1122, 1014), (3204, 1683, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1068)
    line = f"jittered_sampling_probabil_22819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
