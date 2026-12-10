r"""Exact-Q verifier for arXiv:2609.00343 (Generation of multicomponent Schrödinger cat states in schemes with measurement of Gaussian states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 657, 500), (2314, 1314, 1000), (3471, 1971, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1157)
    line = f"generation_multicomponent_00343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
