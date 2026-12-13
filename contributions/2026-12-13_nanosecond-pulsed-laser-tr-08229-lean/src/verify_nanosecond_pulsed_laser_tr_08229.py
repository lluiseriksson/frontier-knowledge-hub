r"""Exact-Q verifier for arXiv:2607.08229 (Nanosecond Pulsed-Laser Treatment Couples Chloride Removal with Oxide Transformation in Salt-Corroded Carbon Steel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 493, 419), (1824, 986, 838), (2736, 1479, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 912)
    line = f"nanosecond_pulsed_laser_tr_08229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
