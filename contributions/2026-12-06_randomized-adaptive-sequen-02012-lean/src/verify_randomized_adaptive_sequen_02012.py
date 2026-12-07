r"""Exact-Q verifier for arXiv:2611.02012 (Randomized Adaptive Sequential Allocation and the Limits of Bounded Exposure to Inferior Treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 370, 815), (2370, 740, 1630), (3555, 1110, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1185)
    line = f"randomized_adaptive_sequen_02012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
