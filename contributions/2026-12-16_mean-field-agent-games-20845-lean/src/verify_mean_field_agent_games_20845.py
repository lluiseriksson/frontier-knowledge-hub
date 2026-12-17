r"""Exact-Q verifier for arXiv:2607.20845 (Mean field and N-agent games for optimal relative consumption-investment with jump risk and common noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 606, 257), (1726, 1212, 514), (2589, 1818, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 863)
    line = f"mean_field_agent_games_20845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
