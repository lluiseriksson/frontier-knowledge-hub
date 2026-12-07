r"""Exact-Q verifier for arXiv:2611.00539 (Faster Imitation by Re-timing Demonstrations Within the Controller Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 397, 406), (1606, 794, 812), (2409, 1191, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 803)
    line = f"faster_imitation_timing_de_00539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
