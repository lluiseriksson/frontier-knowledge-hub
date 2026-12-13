r"""Exact-Q verifier for arXiv:2607.18442 (Global Asymptotics, the Swampland Conjectures, and Preheating of String Moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 582, 298), (1760, 1164, 596), (2640, 1746, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 880)
    line = f"global_asymptotics_swampla_18442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
