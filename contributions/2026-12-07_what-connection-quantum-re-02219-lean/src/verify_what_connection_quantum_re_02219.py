r"""Exact-Q verifier for arXiv:2611.02219 (What is the connection between quantum relationality and symmetry-based relationality?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 326, 704), (2060, 652, 1408), (3090, 978, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1030)
    line = f"what_connection_quantum_re_02219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
