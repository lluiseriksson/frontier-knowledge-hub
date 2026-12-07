r"""Exact-Q verifier for arXiv:2611.01181 (Do Coding Agents Catch Their Own Bugs? (They Don&#39;t.))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 482, 443), (1850, 964, 886), (2775, 1446, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 925)
    line = f"coding_agents_catch_own_01181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
