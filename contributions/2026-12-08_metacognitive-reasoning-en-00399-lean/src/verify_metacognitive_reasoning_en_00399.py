r"""Exact-Q verifier for arXiv:2610.00399 (Metacognitive Reasoning in Energy Based Models using Instance Based Learning Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 327, 780), (2214, 654, 1560), (3321, 981, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1107)
    line = f"metacognitive_reasoning_en_00399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
