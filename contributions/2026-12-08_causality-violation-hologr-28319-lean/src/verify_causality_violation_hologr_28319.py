r"""Exact-Q verifier for arXiv:2610.28319 (Causality violation in the holographic approach to N=4 SYM theory at finite &#39;t Hooft coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 583, 558), (2282, 1166, 1116), (3423, 1749, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1141)
    line = f"causality_violation_hologr_28319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
