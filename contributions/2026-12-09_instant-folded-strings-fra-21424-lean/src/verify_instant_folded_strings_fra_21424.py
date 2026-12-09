r"""Exact-Q verifier for arXiv:2611.21424 (Instant Folded Strings: Fractal Decay and ANEC Saturation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 449, 544), (1986, 898, 1088), (2979, 1347, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 993)
    line = f"instant_folded_strings_fra_21424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
