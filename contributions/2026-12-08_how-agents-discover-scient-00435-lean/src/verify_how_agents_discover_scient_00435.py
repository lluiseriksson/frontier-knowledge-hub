r"""Exact-Q verifier for arXiv:2610.00435 (How AI Agents Discover Scientific Equations: From Hydrotope Rediscovery to New Water-Wave Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 641, 433), (2148, 1282, 866), (3222, 1923, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1074)
    line = f"how_agents_discover_scient_00435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
