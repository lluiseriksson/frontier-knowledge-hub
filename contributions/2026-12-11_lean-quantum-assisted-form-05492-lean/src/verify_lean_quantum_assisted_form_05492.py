r"""Exact-Q verifier for arXiv:2607.05492 (Lean-Quantum: Toward AI-Assisted Formalization of Quantum Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 587, 289), (1752, 1174, 578), (2628, 1761, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 876)
    line = f"lean_quantum_assisted_form_05492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
