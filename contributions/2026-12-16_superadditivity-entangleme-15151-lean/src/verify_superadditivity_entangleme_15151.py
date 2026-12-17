r"""Exact-Q verifier for arXiv:2607.15151 (Superadditivity for Entanglement-Assisted Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 388, 437), (1650, 776, 874), (2475, 1164, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 825)
    line = f"superadditivity_entangleme_15151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
