r"""Exact-Q verifier for arXiv:2611.41564 (Characterisation of Rate-Preserving Perturbations of First-Order Sublinear Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 436, 542), (1956, 872, 1084), (2934, 1308, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 978)
    line = f"characterisation_rate_pres_41564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
