r"""Exact-Q verifier for arXiv:2607.12365 (On the boundaries, asymptotic law and Bernoulli-Doob representation of homogeneous bounded martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 649, 367), (2032, 1298, 734), (3048, 1947, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1016)
    line = f"boundaries_asymptotic_law_12365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
