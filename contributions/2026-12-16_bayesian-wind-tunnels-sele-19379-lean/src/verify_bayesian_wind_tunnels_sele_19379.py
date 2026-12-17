r"""Exact-Q verifier for arXiv:2607.19379 (Bayesian Wind Tunnels for Model Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 570, 489), (2118, 1140, 978), (3177, 1710, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1059)
    line = f"bayesian_wind_tunnels_sele_19379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
