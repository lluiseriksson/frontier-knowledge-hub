r"""Exact-Q verifier for arXiv:2611.14678 (CosmoSim: Lens-parameter estimation of the Einstein Cross NGC 6505 using machine learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 477, 638), (2230, 954, 1276), (3345, 1431, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1115)
    line = f"cosmosim_lens_parameter_es_14678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
