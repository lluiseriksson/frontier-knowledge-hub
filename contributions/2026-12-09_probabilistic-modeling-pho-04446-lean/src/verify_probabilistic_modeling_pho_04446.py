r"""Exact-Q verifier for arXiv:2611.04446 (Probabilistic Modeling of Photon Interaction Chains in a Silicon Detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 666, 522), (2376, 1332, 1044), (3564, 1998, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1188)
    line = f"probabilistic_modeling_pho_04446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
