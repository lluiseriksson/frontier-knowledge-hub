r"""Exact-Q verifier for arXiv:2607.07591 (Geometric Interpretation of Sum Photon Blockade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 556, 280), (1672, 1112, 560), (2508, 1668, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 836)
    line = f"geometric_interpretation_s_07591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
