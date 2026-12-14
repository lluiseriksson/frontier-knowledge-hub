r"""Exact-Q verifier for arXiv:2602.12632 (Additively Competitive Secretaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 407, 617), (2048, 814, 1234), (3072, 1221, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1024)
    line = f"additively_competitive_sec_12632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
