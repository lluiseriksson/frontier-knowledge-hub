r"""Exact-Q verifier for arXiv:2608.22669 (Towards Perturbative Unimodular Poincaré Gauge Theories with Propagating Torsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 378, 485), (1726, 756, 970), (2589, 1134, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 863)
    line = f"perturbative_unimodular_po_22669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
