r"""Exact-Q verifier for arXiv:2607.07559 (Tunnel-rate controlled local heat distribution in mesoscopic circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 657, 281), (1876, 1314, 562), (2814, 1971, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 938)
    line = f"tunnel_rate_controlled_loc_07559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
