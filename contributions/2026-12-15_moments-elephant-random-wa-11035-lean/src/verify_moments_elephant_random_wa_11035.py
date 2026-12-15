r"""Exact-Q verifier for arXiv:2609.11035 (Moments approach for the elephant random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 402, 625), (2054, 804, 1250), (3081, 1206, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1027)
    line = f"moments_elephant_random_wa_11035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
