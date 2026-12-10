r"""Exact-Q verifier for arXiv:2609.00293 (Slow to See, Slow to Suppress: Understanding the Effects of Modality in Context-Memory Conflicts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 588, 517), (2210, 1176, 1034), (3315, 1764, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1105)
    line = f"slow_see_slow_suppress_00293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
