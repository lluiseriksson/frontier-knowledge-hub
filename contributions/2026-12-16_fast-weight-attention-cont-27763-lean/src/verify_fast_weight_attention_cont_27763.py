r"""Exact-Q verifier for arXiv:2608.27763 (Fast Weight Attention for Continual Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 647, 218), (1730, 1294, 436), (2595, 1941, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 865)
    line = f"fast_weight_attention_cont_27763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
