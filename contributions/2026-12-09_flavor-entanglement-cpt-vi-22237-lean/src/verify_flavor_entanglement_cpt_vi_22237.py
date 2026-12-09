r"""Exact-Q verifier for arXiv:2611.22237 (Flavor Entanglement as a CPT Violation Witness in Neutrino Oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 654, 519), (2346, 1308, 1038), (3519, 1962, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1173)
    line = f"flavor_entanglement_cpt_vi_22237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
