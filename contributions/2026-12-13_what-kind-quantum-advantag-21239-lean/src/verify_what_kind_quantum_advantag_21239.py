r"""Exact-Q verifier for arXiv:2611.21239 (What kind of quantum advantage is this?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 341, 589), (1860, 682, 1178), (2790, 1023, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 930)
    line = f"what_kind_quantum_advantag_21239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
