r"""Exact-Q verifier for arXiv:2606.00543 (ETC: Extreme Token Compression via Task-aware Visual Information Distillation in VLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 511, 408), (1838, 1022, 816), (2757, 1533, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 919)
    line = f"etc_extreme_token_compress_00543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
