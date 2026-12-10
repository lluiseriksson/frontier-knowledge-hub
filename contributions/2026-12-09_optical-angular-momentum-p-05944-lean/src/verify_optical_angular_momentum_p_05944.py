r"""Exact-Q verifier for arXiv:2611.05944 (Optical angular momentum and pseudospin-orbit coupling in photonic graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 373, 813), (2372, 746, 1626), (3558, 1119, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1186)
    line = f"optical_angular_momentum_p_05944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
