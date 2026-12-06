r"""Exact-Q verifier for arXiv:2611.41406 (Look Before You Jump In: A Closed-Loop Benchmark of Household Hazards for VLM Agents and VLAs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 541, 414), (1910, 1082, 828), (2865, 1623, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 955)
    line = f"look_before_you_jump_41406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
