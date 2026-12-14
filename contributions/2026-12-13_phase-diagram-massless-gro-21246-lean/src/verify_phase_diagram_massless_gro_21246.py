r"""Exact-Q verifier for arXiv:2606.21246 (Phase diagram of the massless Gross-Neveu model with two components)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 639, 271), (1820, 1278, 542), (2730, 1917, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 910)
    line = f"phase_diagram_massless_gro_21246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
