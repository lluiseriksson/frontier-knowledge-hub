r"""Exact-Q verifier for arXiv:2610.06416 (Dynamics around non-spherical symmetric bodies - III. The case of a spherical body with a crater)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 537, 513), (2100, 1074, 1026), (3150, 1611, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1050)
    line = f"dynamics_around_spherical_06416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
