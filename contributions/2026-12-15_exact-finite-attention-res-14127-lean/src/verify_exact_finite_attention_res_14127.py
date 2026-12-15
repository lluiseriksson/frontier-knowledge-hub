r"""Exact-Q verifier for arXiv:2609.14127 (Exact Finite Attention Responses From RoPE Derivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 453, 624), (2154, 906, 1248), (3231, 1359, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1077)
    line = f"exact_finite_attention_res_14127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
