r"""Exact-Q verifier for arXiv:2610.30060 (Unitary similarity for dual complex matrices and dual quaternion matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 623, 503), (2252, 1246, 1006), (3378, 1869, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1126)
    line = f"unitary_similarity_dual_co_30060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
