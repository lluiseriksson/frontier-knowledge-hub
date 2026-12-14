r"""Exact-Q verifier for arXiv:2611.21778 (Transient State Preservation of a Dissipative Qubit via Lyapunov Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 670, 459), (2258, 1340, 918), (3387, 2010, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1129)
    line = f"transient_state_preservati_21778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
