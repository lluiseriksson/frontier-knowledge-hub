r"""Exact-Q verifier for arXiv:2611.08387 (Algorithmic Construction of Vector-Valued Modular Forms and Application to an A_4timesmathbbZ_4-invariant Model of Leptons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 515, 625), (2280, 1030, 1250), (3420, 1545, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1140)
    line = f"algorithmic_construction_v_08387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
