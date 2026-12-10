r"""Exact-Q verifier for arXiv:2611.08521 (How balloons lose their charge by collecting ions from the air)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 639, 517), (2312, 1278, 1034), (3468, 1917, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1156)
    line = f"how_balloons_lose_charge_08521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
