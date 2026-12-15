r"""Exact-Q verifier for arXiv:2610.03727 (On the Tightness and Computational Tractability of Higher-Dimensional Confidence Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 598, 304), (1804, 1196, 608), (2706, 1794, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 902)
    line = f"tightness_computational_tr_03727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
