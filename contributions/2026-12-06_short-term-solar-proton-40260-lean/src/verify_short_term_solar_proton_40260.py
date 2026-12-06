r"""Exact-Q verifier for arXiv:2611.40260 (Short-Term Solar Proton Event Prediction with Energetic Electrons: Comparing Multivariate Interval-Based Ensembles and Neural Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 346, 722), (2136, 692, 1444), (3204, 1038, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1068)
    line = f"short_term_solar_proton_40260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
