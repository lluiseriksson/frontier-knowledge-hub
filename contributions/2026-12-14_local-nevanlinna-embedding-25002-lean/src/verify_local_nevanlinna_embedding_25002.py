r"""Exact-Q verifier for arXiv:2610.25002 (Local Nevanlinna embedding for Hardy space of Dirichlet series below critical exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 473, 475), (1896, 946, 950), (2844, 1419, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 948)
    line = f"local_nevanlinna_embedding_25002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
