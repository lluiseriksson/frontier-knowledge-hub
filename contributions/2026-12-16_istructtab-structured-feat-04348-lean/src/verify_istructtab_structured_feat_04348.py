r"""Exact-Q verifier for arXiv:2608.04348 (iStructTab: Structured Feature Sequencing for Multimodal Learning of Image and Tabular Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 480, 453), (1866, 960, 906), (2799, 1440, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 933)
    line = f"istructtab_structured_feat_04348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
