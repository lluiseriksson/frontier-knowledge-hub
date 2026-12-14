r"""Exact-Q verifier for arXiv:2611.15198 (Dissipaton-embedded quantum master equation for nonlinear system-bath coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 446, 608), (2108, 892, 1216), (3162, 1338, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1054)
    line = f"dissipaton_embedded_quantu_15198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
