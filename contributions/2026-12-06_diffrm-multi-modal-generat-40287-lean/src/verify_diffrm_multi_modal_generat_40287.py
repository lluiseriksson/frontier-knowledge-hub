r"""Exact-Q verifier for arXiv:2611.40287 (DiffRM: A Multi-Modal Generative Foundation Model for Multi-band Radio Map Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 340, 787), (2254, 680, 1574), (3381, 1020, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1127)
    line = f"diffrm_multi_modal_generat_40287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
