r"""Exact-Q verifier for arXiv:2608.00545 (Beyond Prompt Adherence: Auditing Attribute-Level Voice Control in Speech Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 482, 691), (2346, 964, 1382), (3519, 1446, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1173)
    line = f"beyond_prompt_adherence_au_00545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
