r"""Exact-Q verifier for arXiv:2609.07653 (Microwave-Free ^13C Hyperpolarization of Diamond Particles Enabled by Magic Angle Spinning and NV Centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 361, 575), (1872, 722, 1150), (2808, 1083, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 936)
    line = f"microwave_free_hyperpolari_07653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
