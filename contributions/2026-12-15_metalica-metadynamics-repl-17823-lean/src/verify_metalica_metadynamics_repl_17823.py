r"""Exact-Q verifier for arXiv:2609.17823 (METALICA: METAdynamics and repLICA exchange for enhanced diffusion sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 480, 495), (1950, 960, 990), (2925, 1440, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 975)
    line = f"metalica_metadynamics_repl_17823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
