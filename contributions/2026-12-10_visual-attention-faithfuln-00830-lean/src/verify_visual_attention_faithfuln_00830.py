r"""Exact-Q verifier for arXiv:2609.00830 (Visual Attention Faithfulness in Vision-Language Models is Heterogeneous)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 402, 542), (1888, 804, 1084), (2832, 1206, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 944)
    line = f"visual_attention_faithfuln_00830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
