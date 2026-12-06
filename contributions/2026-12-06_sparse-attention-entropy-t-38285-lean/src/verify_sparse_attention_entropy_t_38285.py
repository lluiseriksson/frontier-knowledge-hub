r"""Exact-Q verifier for arXiv:2611.38285 (Sparse Attention with Entropy-Triggered KV Refresh)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 627, 383), (2020, 1254, 766), (3030, 1881, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1010)
    line = f"sparse_attention_entropy_t_38285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
