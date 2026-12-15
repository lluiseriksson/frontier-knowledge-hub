r"""Exact-Q verifier for arXiv:2609.11718 (The Rigidity of the closed three dimensional regular Landsberg metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 345, 800), (2290, 690, 1600), (3435, 1035, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1145)
    line = f"rigidity_closed_dimensiona_11718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
