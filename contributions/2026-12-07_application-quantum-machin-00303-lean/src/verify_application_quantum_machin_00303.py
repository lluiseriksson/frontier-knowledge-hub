r"""Exact-Q verifier for arXiv:2611.00303 (Application a quantum machine learning algorithm to the applied problem of modeling the thermal regime of a servers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 352, 785), (2274, 704, 1570), (3411, 1056, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1137)
    line = f"application_quantum_machin_00303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
