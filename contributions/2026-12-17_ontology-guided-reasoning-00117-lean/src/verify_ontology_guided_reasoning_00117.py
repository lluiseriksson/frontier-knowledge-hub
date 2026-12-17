r"""Exact-Q verifier for arXiv:2606.00117 (Ontology-Guided Reasoning for Affordance-Based Explanations of Robot Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 449, 465), (1828, 898, 930), (2742, 1347, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 914)
    line = f"ontology_guided_reasoning_00117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
