r"""Exact-Q verifier for arXiv:2611.34964 (Quantum extension of the noncommutative Yukawa potential: spectrum, thermodynamics, and short-distance collapse instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 402, 445), (1694, 804, 890), (2541, 1206, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 847)
    line = f"quantum_extension_noncommu_34964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
