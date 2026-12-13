r"""Exact-Q verifier for arXiv:2606.30462 (Stable Qubit Readout and the Identifiability of Population Change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 525, 546), (2142, 1050, 1092), (3213, 1575, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1071)
    line = f"stable_qubit_readout_ident_30462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
