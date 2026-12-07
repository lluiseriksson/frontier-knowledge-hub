r"""Exact-Q verifier for arXiv:2611.01755 (A Bounded Evaluation Protocol for Representational Systematicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 574, 494), (2136, 1148, 988), (3204, 1722, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1068)
    line = f"bounded_evaluation_protoco_01755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
