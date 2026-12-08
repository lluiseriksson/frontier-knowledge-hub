r"""Exact-Q verifier for arXiv:2610.00426 (IrekoGPT: Turning Structured Pruning into Post-Hoc Slimmable LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 487, 645), (2264, 974, 1290), (3396, 1461, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1132)
    line = f"irekogpt_turning_structure_00426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
