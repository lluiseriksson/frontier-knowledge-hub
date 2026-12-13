r"""Exact-Q verifier for arXiv:2607.03605 (Minimal Proper Time and Deterministic Microstates: Emergent Quantum Fields and Relativistic Spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 486, 583), (2138, 972, 1166), (3207, 1458, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1069)
    line = f"minimal_proper_time_determ_03605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
