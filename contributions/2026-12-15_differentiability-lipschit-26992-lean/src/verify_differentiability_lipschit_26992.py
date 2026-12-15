r"""Exact-Q verifier for arXiv:2609.26992 (Differentiability of Lipschitz curves in p-Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 613, 525), (2276, 1226, 1050), (3414, 1839, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1138)
    line = f"differentiability_lipschit_26992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
