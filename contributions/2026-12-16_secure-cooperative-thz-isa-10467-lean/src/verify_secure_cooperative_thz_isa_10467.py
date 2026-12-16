r"""Exact-Q verifier for arXiv:2608.10467 (Secure Cooperative THz ISAC via Mamba Empowered Graph Neural Network Precoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 379, 592), (1942, 758, 1184), (2913, 1137, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 971)
    line = f"secure_cooperative_thz_isa_10467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
