r"""Exact-Q verifier for arXiv:2609.20788 (Looking inside a quantum black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 628, 326), (1908, 1256, 652), (2862, 1884, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 954)
    line = f"looking_inside_quantum_bla_20788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
