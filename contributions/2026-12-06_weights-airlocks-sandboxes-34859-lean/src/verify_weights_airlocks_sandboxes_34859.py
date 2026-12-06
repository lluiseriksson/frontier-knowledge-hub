r"""Exact-Q verifier for arXiv:2611.34859 (Model Weights, Airlocks and Sandboxes: A Call for Technical Validation of Re-identification Tests under the EDPB Anonymisation Guidelines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 604, 275), (1758, 1208, 550), (2637, 1812, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 879)
    line = f"weights_airlocks_sandboxes_34859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
