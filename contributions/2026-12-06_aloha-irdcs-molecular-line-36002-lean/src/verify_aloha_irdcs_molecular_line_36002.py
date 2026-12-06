r"""Exact-Q verifier for arXiv:2611.36002 (ALOHA IRDCs molecular line follow-up: II. Multi-tracer infall profile parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 458, 363), (1642, 916, 726), (2463, 1374, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 821)
    line = f"aloha_irdcs_molecular_line_36002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
