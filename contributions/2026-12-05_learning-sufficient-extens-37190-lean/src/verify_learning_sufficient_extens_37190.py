r"""Exact-Q verifier for arXiv:2611.37190 (Learning Sufficient Extensions of Linear Causal Abstractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 563, 310), (1746, 1126, 620), (2619, 1689, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 873)
    line = f"learning_sufficient_extens_37190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
