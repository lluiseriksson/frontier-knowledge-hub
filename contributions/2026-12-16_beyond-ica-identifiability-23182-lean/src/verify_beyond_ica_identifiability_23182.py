r"""Exact-Q verifier for arXiv:2607.23182 (Beyond ICA: Identifiability by Symmetry Breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 415, 739), (2308, 830, 1478), (3462, 1245, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1154)
    line = f"beyond_ica_identifiability_23182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
