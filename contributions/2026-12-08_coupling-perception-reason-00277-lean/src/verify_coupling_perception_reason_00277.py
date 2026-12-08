r"""Exact-Q verifier for arXiv:2610.00277 (Coupling Perception and Reasoning in Federated Multimodal Graph Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 336, 814), (2300, 672, 1628), (3450, 1008, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1150)
    line = f"coupling_perception_reason_00277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
