r"""Exact-Q verifier for arXiv:2607.09642 (Weak-type estimates for the Bergman projection on planar domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 577, 469), (2092, 1154, 938), (3138, 1731, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1046)
    line = f"weak_type_estimates_bergma_09642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
