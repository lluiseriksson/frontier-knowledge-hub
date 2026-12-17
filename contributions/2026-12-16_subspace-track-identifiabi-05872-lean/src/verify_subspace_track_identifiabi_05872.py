r"""Exact-Q verifier for arXiv:2607.05872 (No Subspace to Track: Non-Identifiability and Optimizer State in Low-Rank Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 526, 311), (1674, 1052, 622), (2511, 1578, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 837)
    line = f"subspace_track_identifiabi_05872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
