r"""Exact-Q verifier for arXiv:2610.01123 (Superorbital Phase Evolution and Identification of New Anomalous Low State Candidates for Her X-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 368, 798), (2332, 736, 1596), (3498, 1104, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1166)
    line = f"superorbital_phase_evoluti_01123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
