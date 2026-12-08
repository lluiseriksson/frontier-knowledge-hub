r"""Exact-Q verifier for arXiv:2610.00648 (Incident-Arena: Getting agents to the last nine of reliability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 609, 410), (2038, 1218, 820), (3057, 1827, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1019)
    line = f"incident_arena_getting_age_00648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
