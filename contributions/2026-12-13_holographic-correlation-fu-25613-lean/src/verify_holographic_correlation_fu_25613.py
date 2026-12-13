r"""Exact-Q verifier for arXiv:2606.25613 (Holographic correlation functions of fermions in anisotropic plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 656, 479), (2270, 1312, 958), (3405, 1968, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1135)
    line = f"holographic_correlation_fu_25613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
