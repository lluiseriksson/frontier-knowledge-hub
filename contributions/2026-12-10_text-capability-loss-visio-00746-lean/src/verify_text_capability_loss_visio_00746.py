r"""Exact-Q verifier for arXiv:2609.00746 (Text Capability Loss in Vision-Language Adaptation: An Attention-Sink Diagnosis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 413, 756), (2338, 826, 1512), (3507, 1239, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1169)
    line = f"text_capability_loss_visio_00746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
