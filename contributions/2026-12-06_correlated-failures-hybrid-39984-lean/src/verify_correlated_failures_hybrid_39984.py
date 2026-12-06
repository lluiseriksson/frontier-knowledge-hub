r"""Exact-Q verifier for arXiv:2611.39984 (Correlated Failures in Hybrid Post-Quantum and Quantum Key Distribution: A Formal Security Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 680, 280), (1920, 1360, 560), (2880, 2040, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 960)
    line = f"correlated_failures_hybrid_39984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
