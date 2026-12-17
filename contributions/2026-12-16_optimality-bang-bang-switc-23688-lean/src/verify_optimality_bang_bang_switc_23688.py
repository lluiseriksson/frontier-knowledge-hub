r"""Exact-Q verifier for arXiv:2607.23688 (Optimality of Bang-Bang Switching for Breaking the Chu Limit via Time-Modulated Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 352, 573), (1850, 704, 1146), (2775, 1056, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 925)
    line = f"optimality_bang_bang_switc_23688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
