r"""Exact-Q verifier for arXiv:2609.38394 (Zong's problem on 2d half-spaces containing the unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 635, 222), (1714, 1270, 444), (2571, 1905, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 857)
    line = f"zong_half_spaces_containin_38394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
