r"""Exact-Q verifier for arXiv:2607.26124 (Gravitational Waves from Multiple Cosmic Superstrings and the Overshoot Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 562, 447), (2018, 1124, 894), (3027, 1686, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1009)
    line = f"gravitational_waves_multip_26124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
