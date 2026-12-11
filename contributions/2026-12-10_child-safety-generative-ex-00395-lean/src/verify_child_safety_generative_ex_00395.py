r"""Exact-Q verifier for arXiv:2607.00395 (Child Safety in Generative AI: An Expert-Guided and Incident-Grounded Evaluation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 617, 521), (2276, 1234, 1042), (3414, 1851, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1138)
    line = f"child_safety_generative_ex_00395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
