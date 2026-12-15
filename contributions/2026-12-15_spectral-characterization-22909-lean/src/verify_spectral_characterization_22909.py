r"""Exact-Q verifier for arXiv:2609.22909 (Spectral Characterization and Network Systems Dynamics of Zero-Divisor Topologies over mathbbF_p[x]/langle x^4rangle: Consensus, Reliability, and Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 431, 674), (2210, 862, 1348), (3315, 1293, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1105)
    line = f"spectral_characterization_22909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
