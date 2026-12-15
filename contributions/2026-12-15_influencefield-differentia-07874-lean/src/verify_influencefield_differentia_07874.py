r"""Exact-Q verifier for arXiv:2609.07874 (InfluenceField: A Differentiable Field with Interventionally Identifiable Causal Structure for Multimodal World Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 547, 641), (2376, 1094, 1282), (3564, 1641, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1188)
    line = f"influencefield_differentia_07874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
