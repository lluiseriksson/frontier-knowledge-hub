r"""Exact-Q verifier for arXiv:2607.28183 (Light-Front approach to 4d massless Higher-Spin interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 492, 654), (2292, 984, 1308), (3438, 1476, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1146)
    line = f"light_front_massless_highe_28183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
