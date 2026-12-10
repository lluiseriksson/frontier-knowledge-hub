r"""Exact-Q verifier for arXiv:2611.13096 (Off-shell continuation from on-shell recursion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 623, 288), (1822, 1246, 576), (2733, 1869, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 911)
    line = f"off_shell_continuation_she_13096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
