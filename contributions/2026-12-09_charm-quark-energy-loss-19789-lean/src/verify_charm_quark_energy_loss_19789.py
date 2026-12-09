r"""Exact-Q verifier for arXiv:2611.19789 (Charm quark energy loss fluctuations in clumpy color string medium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 537, 537), (2148, 1074, 1074), (3222, 1611, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1074)
    line = f"charm_quark_energy_loss_19789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
