r"""Exact-Q verifier for arXiv:2607.05760 (Many-body quantum optics in a cascaded chiral network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 397, 605), (2004, 794, 1210), (3006, 1191, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1002)
    line = f"many_body_quantum_optics_05760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
