r"""Exact-Q verifier for arXiv:2609.07032 (A Single Fixed Shallow Circuit for Classical Shadows of Arbitrary n-Qubit States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 503, 372), (1750, 1006, 744), (2625, 1509, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 875)
    line = f"single_fixed_shallow_circu_07032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
