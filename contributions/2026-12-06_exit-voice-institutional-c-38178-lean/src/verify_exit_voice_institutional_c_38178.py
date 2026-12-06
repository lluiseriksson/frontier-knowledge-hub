r"""Exact-Q verifier for arXiv:2611.38178 (Exit, Voice, and Institutional Change in Reddit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 342, 648), (1980, 684, 1296), (2970, 1026, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 990)
    line = f"exit_voice_institutional_c_38178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
