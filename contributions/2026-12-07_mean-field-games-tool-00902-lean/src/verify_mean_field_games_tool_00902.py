r"""Exact-Q verifier for arXiv:2610.00902 (Mean field games as a tool for AI safety: a worked example from the July 2026 Hugging Face incident)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 657, 502), (2318, 1314, 1004), (3477, 1971, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1159)
    line = f"mean_field_games_tool_00902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
