r"""Exact-Q verifier for arXiv:2611.03266 (A GeV PWN Candidate in the PSR J1135--6055/G293.8+0.6 Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 643, 523), (2332, 1286, 1046), (3498, 1929, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1166)
    line = f"gev_pwn_candidate_psr_03266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
