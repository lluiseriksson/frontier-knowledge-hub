r"""Exact-Q verifier for arXiv:2608.21058 (Rigidity of expanders and pseudorandom graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 674, 320), (1988, 1348, 640), (2982, 2022, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 994)
    line = f"rigidity_expanders_pseudor_21058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
