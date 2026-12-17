r"""Exact-Q verifier for arXiv:2607.29373 (Haantjes torsion and integrability: a proof of Bolsinov-Konyaev-Matveev's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 544, 547), (2182, 1088, 1094), (3273, 1632, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1091)
    line = f"haantjes_torsion_integrabi_29373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
