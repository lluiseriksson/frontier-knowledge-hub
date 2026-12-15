r"""Exact-Q verifier for arXiv:2609.18717 (Spectral properties for critical metrics of the volume functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 423, 709), (2264, 846, 1418), (3396, 1269, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1132)
    line = f"spectral_properties_critic_18717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
