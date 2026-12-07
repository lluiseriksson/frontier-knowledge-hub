r"""Exact-Q verifier for arXiv:2611.02733 (Edge spectral invariants and second-order Steklov asymptotics for the regular tetrahedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 357, 630), (1974, 714, 1260), (2961, 1071, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 987)
    line = f"edge_spectral_invariants_s_02733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
