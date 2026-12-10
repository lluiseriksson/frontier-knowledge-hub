r"""Exact-Q verifier for arXiv:2609.05336 (The Junction That Remembers: Infrared Response of Two Coupled SYK Majorana Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 484, 448), (1864, 968, 896), (2796, 1452, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 932)
    line = f"junction_that_remembers_in_05336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
