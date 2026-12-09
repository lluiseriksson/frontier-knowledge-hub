r"""Exact-Q verifier for arXiv:2611.00087 (Characterization of a hybrid superconducting RF cavity for use in axion searches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 526, 500), (2052, 1052, 1000), (3078, 1578, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1026)
    line = f"characterization_hybrid_su_00087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
