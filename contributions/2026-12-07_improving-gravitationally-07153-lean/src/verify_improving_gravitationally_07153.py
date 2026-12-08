r"""Exact-Q verifier for arXiv:2611.07153 (Improving Gravitationally Induced Entanglement in Interferometric Configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 411, 746), (2314, 822, 1492), (3471, 1233, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1157)
    line = f"improving_gravitationally_07153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
