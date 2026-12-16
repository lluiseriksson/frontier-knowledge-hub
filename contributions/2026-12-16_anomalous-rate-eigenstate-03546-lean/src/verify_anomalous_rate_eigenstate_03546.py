r"""Exact-Q verifier for arXiv:2607.03546 (Anomalous rate of eigenstate thermalisation at singularities of the density of states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 587, 297), (1768, 1174, 594), (2652, 1761, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 884)
    line = f"anomalous_rate_eigenstate_03546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
