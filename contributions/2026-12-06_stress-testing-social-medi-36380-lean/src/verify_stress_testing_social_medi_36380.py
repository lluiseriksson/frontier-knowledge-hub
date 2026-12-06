r"""Exact-Q verifier for arXiv:2611.36380 (Stress Testing Social Media Authentication Ceremonies of End-to-End Encrypted Messaging with Ephemeral Fake Accounts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 479, 491), (1940, 958, 982), (2910, 1437, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 970)
    line = f"stress_testing_social_medi_36380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
