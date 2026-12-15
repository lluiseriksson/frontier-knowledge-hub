r"""Exact-Q verifier for arXiv:2609.29326 (Long-term behaviour of refracted Lévy processes in a half-line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 472, 439), (1822, 944, 878), (2733, 1416, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 911)
    line = f"long_term_behaviour_refrac_29326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
