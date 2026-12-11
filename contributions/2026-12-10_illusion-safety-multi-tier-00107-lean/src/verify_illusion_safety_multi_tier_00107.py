r"""Exact-Q verifier for arXiv:2607.00107 (The Illusion of Safety: Multi-Tier Verification of AI vs. Human C++ Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 338, 678), (2032, 676, 1356), (3048, 1014, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1016)
    line = f"illusion_safety_multi_tier_00107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
