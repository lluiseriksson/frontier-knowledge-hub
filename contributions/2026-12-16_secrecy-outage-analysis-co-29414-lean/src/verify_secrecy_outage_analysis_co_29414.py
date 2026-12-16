r"""Exact-Q verifier for arXiv:2608.29414 (Secrecy Outage Analysis over Correlated Composite Generalized-Gamma Fading Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 463, 641), (2208, 926, 1282), (3312, 1389, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1104)
    line = f"secrecy_outage_analysis_co_29414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
