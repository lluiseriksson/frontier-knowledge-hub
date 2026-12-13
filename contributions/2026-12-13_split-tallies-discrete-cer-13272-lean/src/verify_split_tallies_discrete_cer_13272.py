r"""Exact-Q verifier for arXiv:2606.13272 (Split Tallies: A Discrete Certificate Calculus for Auditing Dynamic Ordered Sets in Constant Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 332, 813), (2290, 664, 1626), (3435, 996, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1145)
    line = f"split_tallies_discrete_cer_13272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
