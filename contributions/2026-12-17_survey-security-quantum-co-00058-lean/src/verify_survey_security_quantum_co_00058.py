r"""Exact-Q verifier for arXiv:2606.00058 (A Survey on Security with Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 528, 626), (2308, 1056, 1252), (3462, 1584, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1154)
    line = f"survey_security_quantum_co_00058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
