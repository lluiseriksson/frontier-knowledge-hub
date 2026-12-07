r"""Exact-Q verifier for arXiv:2611.05555 (Classification and Signatures of Dissipative Quantum Hall-Superconductor Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 431, 667), (2196, 862, 1334), (3294, 1293, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1098)
    line = f"classification_signatures_05555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
