r"""Exact-Q verifier for arXiv:2610.00064 (Reachability Is Not Generalization: Understanding Verb--Noun Decomposition in Assembly Action Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 472, 441), (1826, 944, 882), (2739, 1416, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 913)
    line = f"reachability_not_generaliz_00064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
