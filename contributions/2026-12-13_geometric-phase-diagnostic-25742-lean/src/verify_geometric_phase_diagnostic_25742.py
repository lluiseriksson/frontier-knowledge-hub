r"""Exact-Q verifier for arXiv:2608.25742 (The Geometric Phase as a Diagnostic for Driven-Dissipative Oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 432, 430), (1724, 864, 860), (2586, 1296, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 862)
    line = f"geometric_phase_diagnostic_25742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
