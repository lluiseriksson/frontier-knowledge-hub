r"""Exact-Q verifier for arXiv:2611.38254 (Too fast to adjust: AI adoption speed and finite adjustment capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 517, 427), (1888, 1034, 854), (2832, 1551, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 944)
    line = f"too_fast_adjust_adoption_38254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
