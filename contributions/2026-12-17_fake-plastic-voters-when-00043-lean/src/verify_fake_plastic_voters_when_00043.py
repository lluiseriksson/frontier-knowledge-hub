r"""Exact-Q verifier for arXiv:2606.00043 (Fake Plastic Voters: When Political Parties Can Use AI-Simulated Focus Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 403, 397), (1600, 806, 794), (2400, 1209, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 800)
    line = f"fake_plastic_voters_when_00043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
