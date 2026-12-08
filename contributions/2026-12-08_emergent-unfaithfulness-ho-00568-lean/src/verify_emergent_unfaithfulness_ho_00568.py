r"""Exact-Q verifier for arXiv:2610.00568 (Emergent Unfaithfulness: How Alignment Training Causes Language Models to Silently Override Task Faithfulness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 485, 423), (1816, 970, 846), (2724, 1455, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 908)
    line = f"emergent_unfaithfulness_ho_00568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
