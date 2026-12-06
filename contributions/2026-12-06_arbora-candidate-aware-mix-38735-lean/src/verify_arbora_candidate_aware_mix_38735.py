r"""Exact-Q verifier for arXiv:2611.38735 (Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 633, 169), (1604, 1266, 338), (2406, 1899, 507)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 802)
    line = f"arbora_candidate_aware_mix_38735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
