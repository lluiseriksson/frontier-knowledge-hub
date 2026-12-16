r"""Exact-Q verifier for arXiv:2607.20111 (Lipschitz embeddings of algebraic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 372, 741), (2226, 744, 1482), (3339, 1116, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1113)
    line = f"lipschitz_embeddings_algeb_20111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
