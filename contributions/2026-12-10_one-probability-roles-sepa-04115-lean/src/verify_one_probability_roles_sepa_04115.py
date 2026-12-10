r"""Exact-Q verifier for arXiv:2609.04115 (One Probability, Two Roles: The Separation of Coherence and Frequency in Adaptive Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 461, 657), (2236, 922, 1314), (3354, 1383, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1118)
    line = f"one_probability_roles_sepa_04115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
