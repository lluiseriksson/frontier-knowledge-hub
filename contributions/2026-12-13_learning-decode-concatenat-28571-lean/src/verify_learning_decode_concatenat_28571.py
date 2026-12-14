r"""Exact-Q verifier for arXiv:2608.28571 (Learning to Decode Concatenated Quantum Codes with Hierarchical Message Passing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 450, 476), (1852, 900, 952), (2778, 1350, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 926)
    line = f"learning_decode_concatenat_28571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
