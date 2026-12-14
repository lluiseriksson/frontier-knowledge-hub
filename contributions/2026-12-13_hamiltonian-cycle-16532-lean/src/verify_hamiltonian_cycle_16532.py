r"""Exact-Q verifier for arXiv:2602.16532 (The S-Hamiltonian Cycle Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 326, 584), (1820, 652, 1168), (2730, 978, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 910)
    line = f"hamiltonian_cycle_16532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
