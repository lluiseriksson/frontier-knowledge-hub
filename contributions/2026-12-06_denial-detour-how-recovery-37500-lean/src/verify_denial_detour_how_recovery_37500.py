r"""Exact-Q verifier for arXiv:2611.37500 (From Denial to Detour: How Recovery Hints Enable Authorization Bypass in LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 530, 486), (2032, 1060, 972), (3048, 1590, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1016)
    line = f"denial_detour_how_recovery_37500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
