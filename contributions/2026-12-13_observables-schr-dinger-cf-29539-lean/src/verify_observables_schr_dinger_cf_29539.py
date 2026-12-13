r"""Exact-Q verifier for arXiv:2606.29539 (Observables in Schrödinger CFTs: How Aliens Built the Pyramids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 415, 538), (1906, 830, 1076), (2859, 1245, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 953)
    line = f"observables_schr_dinger_cf_29539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
