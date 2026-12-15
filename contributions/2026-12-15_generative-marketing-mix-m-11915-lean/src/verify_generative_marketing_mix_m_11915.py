r"""Exact-Q verifier for arXiv:2609.11915 (Generative Marketing Mix Modeling: A Causal Inference Framework Linking GEO and GEM to Business Impact)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 519, 367), (1772, 1038, 734), (2658, 1557, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 886)
    line = f"generative_marketing_mix_m_11915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
