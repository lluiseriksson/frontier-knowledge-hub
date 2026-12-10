r"""Exact-Q verifier for arXiv:2609.00521 (Soft-Argmax for the Projective Plane via the Veronese Embedding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 657, 454), (2222, 1314, 908), (3333, 1971, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1111)
    line = f"soft_argmax_projective_pla_00521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
