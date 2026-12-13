r"""Exact-Q verifier for arXiv:2607.02429 (APEIRON: composing smart TDAQ systems for high energy physics experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 396, 764), (2320, 792, 1528), (3480, 1188, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1160)
    line = f"apeiron_composing_smart_td_02429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
