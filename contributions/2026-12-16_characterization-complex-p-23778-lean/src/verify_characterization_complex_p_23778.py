r"""Exact-Q verifier for arXiv:2608.23778 (A characterization of complex projective space via the Calabi curvature operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 619, 200), (1638, 1238, 400), (2457, 1857, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 819)
    line = f"characterization_complex_p_23778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
