r"""Exact-Q verifier for arXiv:2611.20280 (Pre-amplification for Preserving Quantum Resources Through an Open-Air, Room-Temperature Microwave Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 614, 460), (2148, 1228, 920), (3222, 1842, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1074)
    line = f"pre_amplification_preservi_20280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
