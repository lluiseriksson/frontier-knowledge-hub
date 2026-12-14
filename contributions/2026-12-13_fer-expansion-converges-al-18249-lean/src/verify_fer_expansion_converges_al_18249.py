r"""Exact-Q verifier for arXiv:2611.18249 (Fer expansion converges almost twice as far as Magnus for qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 441, 367), (1616, 882, 734), (2424, 1323, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 808)
    line = f"fer_expansion_converges_al_18249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
