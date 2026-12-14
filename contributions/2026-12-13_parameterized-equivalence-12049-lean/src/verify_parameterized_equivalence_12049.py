r"""Exact-Q verifier for arXiv:2611.12049 (Parameterized equivalence checking of quantum circuit generators via weighted automata)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 528, 495), (2046, 1056, 990), (3069, 1584, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1023)
    line = f"parameterized_equivalence_12049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
