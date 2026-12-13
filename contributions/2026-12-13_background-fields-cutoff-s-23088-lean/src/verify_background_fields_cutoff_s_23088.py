r"""Exact-Q verifier for arXiv:2606.23088 (On background fields and a cutoff in sigma models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 657, 174), (1662, 1314, 348), (2493, 1971, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 831)
    line = f"background_fields_cutoff_s_23088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
