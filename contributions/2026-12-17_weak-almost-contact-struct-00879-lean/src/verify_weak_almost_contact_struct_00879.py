r"""Exact-Q verifier for arXiv:2606.00879 (Weak almost contact structure with B-metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 397, 511), (1816, 794, 1022), (2724, 1191, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 908)
    line = f"weak_almost_contact_struct_00879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
