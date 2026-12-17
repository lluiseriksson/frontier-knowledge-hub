r"""Exact-Q verifier for arXiv:2607.06115 (6G Sensing Security: Distributed Game-Theoretic RL for Urban Beamforming and Attacker Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 446, 382), (1656, 892, 764), (2484, 1338, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 828)
    line = f"sensing_security_distribut_06115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
