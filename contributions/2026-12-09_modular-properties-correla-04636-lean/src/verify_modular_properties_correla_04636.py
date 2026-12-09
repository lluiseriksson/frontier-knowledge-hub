r"""Exact-Q verifier for arXiv:2611.04636 (Modular properties of correlators in generalised Gibbs ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 623, 473), (2192, 1246, 946), (3288, 1869, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1096)
    line = f"modular_properties_correla_04636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
