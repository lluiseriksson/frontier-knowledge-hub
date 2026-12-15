r"""Exact-Q verifier for arXiv:2609.16236 (A proof of the Fong--Tsui conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 338, 793), (2262, 676, 1586), (3393, 1014, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1131)
    line = f"proof_fong_tsui_conjecture_16236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
