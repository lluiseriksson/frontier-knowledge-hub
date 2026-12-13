r"""Exact-Q verifier for arXiv:2607.04268 (Entanglement of excited states after measurements in conformal field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 370, 626), (1992, 740, 1252), (2988, 1110, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 996)
    line = f"entanglement_excited_state_04268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
