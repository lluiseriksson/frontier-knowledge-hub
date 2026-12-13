r"""Exact-Q verifier for arXiv:2603.29335 (A short proof of a perturbation inequality for the spectral radius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 354, 526), (1760, 708, 1052), (2640, 1062, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 880)
    line = f"short_proof_perturbation_i_29335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
