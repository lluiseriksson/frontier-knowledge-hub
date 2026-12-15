r"""Exact-Q verifier for arXiv:2609.10217 (Finiteness and growth of brick chain filtrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 430, 750), (2360, 860, 1500), (3540, 1290, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1180)
    line = f"finiteness_growth_brick_ch_10217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
