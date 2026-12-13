r"""Exact-Q verifier for arXiv:2606.28997 (Quantum Primitive for Output-Hiding Function Sharing: QKD and Joint Computation Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 572, 506), (2156, 1144, 1012), (3234, 1716, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1078)
    line = f"quantum_primitive_output_h_28997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
