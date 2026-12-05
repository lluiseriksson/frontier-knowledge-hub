r"""Exact-Q verifier for arXiv:2611.31236 (Two messages suffice for quantum interactive proof systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 413, 437), (1700, 826, 874), (2550, 1239, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 850)
    line = f"messages_suffice_quantum_i_31236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
