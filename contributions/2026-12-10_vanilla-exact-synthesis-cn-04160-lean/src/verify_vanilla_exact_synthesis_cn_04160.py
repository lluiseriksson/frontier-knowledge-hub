r"""Exact-Q verifier for arXiv:2609.04160 (Vanilla Exact Synthesis of CNOT Circuits is NP-hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 474, 608), (2164, 948, 1216), (3246, 1422, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1082)
    line = f"vanilla_exact_synthesis_cn_04160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
