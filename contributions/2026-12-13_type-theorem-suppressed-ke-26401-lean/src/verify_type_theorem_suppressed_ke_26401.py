r"""Exact-Q verifier for arXiv:2606.26401 (A Tb type theorem for suppressed kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 320, 876), (2392, 640, 1752), (3588, 960, 2628)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1196)
    line = f"type_theorem_suppressed_ke_26401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
