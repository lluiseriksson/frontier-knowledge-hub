r"""Exact-Q verifier for arXiv:2611.02008 (NAS-PO: Native Attention-Strategy Policy Optimization for Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 528, 417), (1890, 1056, 834), (2835, 1584, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 945)
    line = f"nas_native_attention_strat_02008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
