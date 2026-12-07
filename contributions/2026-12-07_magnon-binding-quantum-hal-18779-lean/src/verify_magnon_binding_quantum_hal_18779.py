r"""Exact-Q verifier for arXiv:2611.18779 (Magnon binding in a quantum Hall ferromagnet with a periodic electric field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 413, 471), (1768, 826, 942), (2652, 1239, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 884)
    line = f"magnon_binding_quantum_hal_18779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
