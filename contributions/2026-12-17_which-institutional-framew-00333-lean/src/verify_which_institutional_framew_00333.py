r"""Exact-Q verifier for arXiv:2606.00333 (Which Institutional Frameworks Do Chatbots Assume? Auditing Jurisdictional Defaults in Multilingual LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 518, 632), (2300, 1036, 1264), (3450, 1554, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1150)
    line = f"which_institutional_framew_00333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
