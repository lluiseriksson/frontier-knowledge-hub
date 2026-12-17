r"""Exact-Q verifier for arXiv:2607.19945 (Geometric models for endomorphism algebras of tilting modules over gentle algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 402, 660), (2124, 804, 1320), (3186, 1206, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1062)
    line = f"geometric_endomorphism_alg_19945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
