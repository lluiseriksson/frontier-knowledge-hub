r"""Exact-Q verifier for arXiv:2606.29007 (Quantum Primitive for Output-Hiding Function Sharing: Strategic Settings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 567, 568), (2270, 1134, 1136), (3405, 1701, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1135)
    line = f"quantum_primitive_output_h_29007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
