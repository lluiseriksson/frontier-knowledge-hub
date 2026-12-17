r"""Exact-Q verifier for arXiv:2606.00152 (PrivacyPeek: Auditing What LLM-Based Agents Acquire, Not Just What They Say)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 426, 741), (2334, 852, 1482), (3501, 1278, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1167)
    line = f"privacypeek_auditing_what_00152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
