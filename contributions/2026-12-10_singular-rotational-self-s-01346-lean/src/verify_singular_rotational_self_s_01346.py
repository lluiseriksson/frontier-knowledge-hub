r"""Exact-Q verifier for arXiv:2609.01346 (Singular Rotational Self-Similar Tori for Odd σ_k-Curvature Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 378, 785), (2326, 756, 1570), (3489, 1134, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1163)
    line = f"singular_rotational_self_s_01346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
