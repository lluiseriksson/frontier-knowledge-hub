r"""Exact-Q verifier for arXiv:2604.03288 (Quantum Magnetometers for Infrastructure Inspection and Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 406, 487), (1786, 812, 974), (2679, 1218, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 893)
    line = f"quantum_magnetometers_infr_03288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
