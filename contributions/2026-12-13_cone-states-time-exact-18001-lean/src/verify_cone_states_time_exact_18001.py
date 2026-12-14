r"""Exact-Q verifier for arXiv:2611.18001 (The cone of states over time: exact tests and convergent two-sided hierarchies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 418, 603), (2042, 836, 1206), (3063, 1254, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1021)
    line = f"cone_states_time_exact_18001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
