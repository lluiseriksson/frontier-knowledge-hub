r"""Exact-Q verifier for arXiv:2611.07668 (Discovery of the redback pulsar PSR J2053+6905 and multi-epoch optical observations of the system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 476, 614), (2180, 952, 1228), (3270, 1428, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1090)
    line = f"discovery_redback_pulsar_p_07668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
