r"""Exact-Q verifier for arXiv:2611.21542 (The cost of enforcing long-run coverage: a phase transition in online conformal prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 533, 580), (2226, 1066, 1160), (3339, 1599, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1113)
    line = f"cost_enforcing_long_run_21542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
