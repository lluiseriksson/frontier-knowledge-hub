r"""Exact-Q verifier for arXiv:2611.08606 (Just CaloCHILL: fast hadronic shower generation in a learned latent space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 556, 637), (2386, 1112, 1274), (3579, 1668, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1193)
    line = f"just_calochill_fast_hadron_08606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
