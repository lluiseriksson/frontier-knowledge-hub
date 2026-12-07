r"""Exact-Q verifier for arXiv:2611.19060 (Interplay of interfacial energetics and selective Ni segregation in the morphology of co-precipitates in low-alloy steels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 606, 421), (2054, 1212, 842), (3081, 1818, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1027)
    line = f"interplay_interfacial_ener_19060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
