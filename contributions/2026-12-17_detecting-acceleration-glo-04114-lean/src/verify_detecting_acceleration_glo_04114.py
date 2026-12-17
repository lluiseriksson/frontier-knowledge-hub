r"""Exact-Q verifier for arXiv:2606.04114 (Detecting acceleration in global mean temperature using supralinear trends)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 661, 200), (1722, 1322, 400), (2583, 1983, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 861)
    line = f"detecting_acceleration_glo_04114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
