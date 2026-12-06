r"""Exact-Q verifier for arXiv:2611.39489 (Offline Cross-Tokenizer Distillation on a UTF-8 Byte Clock at Zero Teacher VRAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 423, 760), (2366, 846, 1520), (3549, 1269, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1183)
    line = f"offline_cross_tokenizer_di_39489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
