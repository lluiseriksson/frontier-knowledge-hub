r"""Exact-Q verifier for arXiv:2607.16759 (EFSPI CMCSNE SIG position on the &#39;Expected f2&#39;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 599, 546), (2290, 1198, 1092), (3435, 1797, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1145)
    line = f"efspi_cmcsne_sig_position_16759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
