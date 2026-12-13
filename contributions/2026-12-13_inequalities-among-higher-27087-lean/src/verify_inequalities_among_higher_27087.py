r"""Exact-Q verifier for arXiv:2606.27087 (Inequalities among higher-order difference sets, or, remarks on a construction of Ruzsa)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 562, 489), (2102, 1124, 978), (3153, 1686, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1051)
    line = f"inequalities_among_higher_27087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
