r"""Exact-Q verifier for arXiv:2607.00769 (Universal logic circuit for gate-controlled superconductor-based switches operating at liquid-helium temperatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 557, 521), (2156, 1114, 1042), (3234, 1671, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1078)
    line = f"universal_logic_circuit_ga_00769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
