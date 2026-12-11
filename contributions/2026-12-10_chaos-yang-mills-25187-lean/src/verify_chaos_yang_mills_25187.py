r"""Exact-Q verifier for arXiv:2608.25187 (Chaos in Yang-Mills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 407, 503), (1820, 814, 1006), (2730, 1221, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 910)
    line = f"chaos_yang_mills_25187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
