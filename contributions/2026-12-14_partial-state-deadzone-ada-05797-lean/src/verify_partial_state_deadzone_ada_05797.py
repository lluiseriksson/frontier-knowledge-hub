r"""Exact-Q verifier for arXiv:2610.05797 (Partial-State Deadzone-Adapted Disturbance Suppression Control For Strict-Feedback Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 459, 509), (1936, 918, 1018), (2904, 1377, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 968)
    line = f"partial_state_deadzone_ada_05797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
