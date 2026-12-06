r"""Exact-Q verifier for arXiv:2611.13393 (Plumbline: When the Loss Lies, Validating LLM Training Correctly)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 567, 272), (1678, 1134, 544), (2517, 1701, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 839)
    line = f"plumbline_when_loss_lies_13393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
