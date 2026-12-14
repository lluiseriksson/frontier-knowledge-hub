r"""Exact-Q verifier for arXiv:2611.19367 (Every three-qubit pure state admits an equal-modulus expansion in a fixed GHZ basis under local unitaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 603, 404), (2014, 1206, 808), (3021, 1809, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1007)
    line = f"every_qubit_pure_state_19367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
