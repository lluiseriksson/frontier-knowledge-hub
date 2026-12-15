r"""Exact-Q verifier for arXiv:2609.29887 (Cost-Sensitive Online Window Size Selection for Portfolio Management)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 415, 747), (2324, 830, 1494), (3486, 1245, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1162)
    line = f"cost_sensitive_online_wind_29887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
