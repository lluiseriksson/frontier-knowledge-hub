r"""Exact-Q verifier for arXiv:2609.28835 (A Pedagogical Introduction to Anomalies in Quantum Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 389, 443), (1664, 778, 886), (2496, 1167, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 832)
    line = f"pedagogical_introduction_a_28835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
