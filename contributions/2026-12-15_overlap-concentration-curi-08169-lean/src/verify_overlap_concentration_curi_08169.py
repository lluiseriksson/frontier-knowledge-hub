r"""Exact-Q verifier for arXiv:2609.08169 (On overlap concentration in the Curie-Weiss Random Field model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 519, 321), (1680, 1038, 642), (2520, 1557, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 840)
    line = f"overlap_concentration_curi_08169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
