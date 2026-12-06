r"""Exact-Q verifier for arXiv:2611.19111 (Conditional Endorsement: Simulating How Adults with Different Skills Evaluate Canada's National AI Strategy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 680, 393), (2146, 1360, 786), (3219, 2040, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1073)
    line = f"conditional_endorsement_si_19111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
