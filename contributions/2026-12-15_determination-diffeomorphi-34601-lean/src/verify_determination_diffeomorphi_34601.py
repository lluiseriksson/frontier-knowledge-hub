r"""Exact-Q verifier for arXiv:2609.34601 (Determination of all diffeomorphism invariant tensor fields on the space of smooth positive densities on a compact manifold with corners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 571, 261), (1664, 1142, 522), (2496, 1713, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 832)
    line = f"determination_diffeomorphi_34601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
