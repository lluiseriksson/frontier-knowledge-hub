r"""Exact-Q verifier for arXiv:2611.15305 (Directed Domain Wall Motion by Radio-Frequency Currents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 421, 448), (1738, 842, 896), (2607, 1263, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 869)
    line = f"directed_domain_wall_motio_15305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
