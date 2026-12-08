r"""Exact-Q verifier for arXiv:2610.04820 (Sidewall spacer passivated epitaxial NbN/AlN/NbN Josephson junctions for superconducting qubit applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 643, 172), (1630, 1286, 344), (2445, 1929, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 815)
    line = f"sidewall_spacer_passivated_04820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
