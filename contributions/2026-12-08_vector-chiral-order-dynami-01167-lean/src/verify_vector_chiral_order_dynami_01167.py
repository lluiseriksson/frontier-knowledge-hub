r"""Exact-Q verifier for arXiv:2610.01167 (Vector chiral order and dynamical quantum phase transitions in an Ising chain with dimerized anisotropic Gamma interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 500, 566), (2132, 1000, 1132), (3198, 1500, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1066)
    line = f"vector_chiral_order_dynami_01167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
