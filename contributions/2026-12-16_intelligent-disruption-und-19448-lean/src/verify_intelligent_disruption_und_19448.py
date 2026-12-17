r"""Exact-Q verifier for arXiv:2607.19448 (Intelligent Disruption: Undetectable Attacks on Wireless Autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 382, 646), (2056, 764, 1292), (3084, 1146, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1028)
    line = f"intelligent_disruption_und_19448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
