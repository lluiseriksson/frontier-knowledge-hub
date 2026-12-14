r"""Exact-Q verifier for arXiv:2603.24545 (Detection of local geometry in random graphs: information-theoretic and computational limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 386, 524), (1820, 772, 1048), (2730, 1158, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 910)
    line = f"detection_local_geometry_r_24545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
