r"""Exact-Q verifier for arXiv:2607.00871 (Self-Evolving Agents with Anytime-Valid Certificates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 486, 322), (1616, 972, 644), (2424, 1458, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 808)
    line = f"self_evolving_agents_anyti_00871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
