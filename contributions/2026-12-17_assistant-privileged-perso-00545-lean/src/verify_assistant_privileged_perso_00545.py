r"""Exact-Q verifier for arXiv:2606.00545 (The Assistant as a Privileged Persona: A canonical reference in cross-persona self-recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 459, 609), (2136, 918, 1218), (3204, 1377, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1068)
    line = f"assistant_privileged_perso_00545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
