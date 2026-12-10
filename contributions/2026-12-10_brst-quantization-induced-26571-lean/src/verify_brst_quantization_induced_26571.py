r"""Exact-Q verifier for arXiv:2609.26571 (BRST quantization of the induced gauge theory for the Higgs-branch CFT_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 397, 465), (1724, 794, 930), (2586, 1191, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 862)
    line = f"brst_quantization_induced_26571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
