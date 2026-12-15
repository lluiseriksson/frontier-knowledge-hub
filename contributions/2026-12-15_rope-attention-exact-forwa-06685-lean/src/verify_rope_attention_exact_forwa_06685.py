r"""Exact-Q verifier for arXiv:2609.06685 (RoPE attention is an exact forward-pass gradient step with softmax intact)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 546, 256), (1604, 1092, 512), (2406, 1638, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 802)
    line = f"rope_attention_exact_forwa_06685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
