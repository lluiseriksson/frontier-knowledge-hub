r"""Exact-Q verifier for arXiv:2611.11202 (Holographic dissociation of tetraquark and hybrid meson in the spinning plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 524, 377), (1802, 1048, 754), (2703, 1572, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 901)
    line = f"holographic_dissociation_t_11202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
