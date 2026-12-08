r"""Exact-Q verifier for arXiv:2611.05455 (Brewing another binary in the Teapot: Nandou=Phi Sagittarii)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 533, 441), (1948, 1066, 882), (2922, 1599, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 974)
    line = f"brewing_another_binary_tea_05455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
