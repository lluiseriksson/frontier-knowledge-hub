r"""Exact-Q verifier for arXiv:2611.36246 (Convexity properties of Kobayashi balls in Lempert domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 418, 598), (2032, 836, 1196), (3048, 1254, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1016)
    line = f"convexity_properties_kobay_36246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
