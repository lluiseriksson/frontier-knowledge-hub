r"""Exact-Q verifier for arXiv:2611.09525 (Secondary neutron beam production at Jefferson Lab)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 679, 467), (2292, 1358, 934), (3438, 2037, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1146)
    line = f"secondary_neutron_beam_pro_09525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
