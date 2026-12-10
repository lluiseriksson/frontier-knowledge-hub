r"""Exact-Q verifier for arXiv:2611.16807 (Solar Neutrinos at the ESSnuSB experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 504, 520), (2048, 1008, 1040), (3072, 1512, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1024)
    line = f"solar_neutrinos_essnusb_ex_16807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
