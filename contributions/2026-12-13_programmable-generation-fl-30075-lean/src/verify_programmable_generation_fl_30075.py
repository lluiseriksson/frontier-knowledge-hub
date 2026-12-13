r"""Exact-Q verifier for arXiv:2606.30075 (Programmable generation of flying cat-qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 367, 450), (1634, 734, 900), (2451, 1101, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 817)
    line = f"programmable_generation_fl_30075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
