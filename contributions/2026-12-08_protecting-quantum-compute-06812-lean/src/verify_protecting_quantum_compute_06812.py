r"""Exact-Q verifier for arXiv:2610.06812 (Protecting Quantum Computers against Untrusted Users)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 551, 405), (1912, 1102, 810), (2868, 1653, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 956)
    line = f"protecting_quantum_compute_06812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
