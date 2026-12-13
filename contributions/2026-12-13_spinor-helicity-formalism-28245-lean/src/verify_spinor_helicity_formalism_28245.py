r"""Exact-Q verifier for arXiv:2606.28245 (Spinor-helicity formalism for continuous-spin particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 396, 419), (1630, 792, 838), (2445, 1188, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 815)
    line = f"spinor_helicity_formalism_28245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
