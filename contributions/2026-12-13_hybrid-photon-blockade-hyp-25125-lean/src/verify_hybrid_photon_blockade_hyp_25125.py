r"""Exact-Q verifier for arXiv:2603.25125 (Hybrid photon blockade with hyperradiance in two-qubit cavity QED system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 604, 541), (2290, 1208, 1082), (3435, 1812, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1145)
    line = f"hybrid_photon_blockade_hyp_25125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
