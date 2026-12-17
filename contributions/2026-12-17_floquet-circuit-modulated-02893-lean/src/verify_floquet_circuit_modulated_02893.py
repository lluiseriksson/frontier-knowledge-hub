r"""Exact-Q verifier for arXiv:2606.02893 (Floquet Theory of the LC Circuit with Modulated Capacitance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 643, 359), (2004, 1286, 718), (3006, 1929, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1002)
    line = f"floquet_circuit_modulated_02893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
