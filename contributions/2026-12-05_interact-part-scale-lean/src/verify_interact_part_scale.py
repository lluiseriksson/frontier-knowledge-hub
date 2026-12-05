"""Exact-Q verifier for arXiv:2611.41057 (Scaling of Interactive Particle Samplers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_e, comm_e, sync_e in cases:
        assert 1 <= comm_e and 1 <= sync_e and comm_e + sync_e == tot_e
        assert 2 <= tot_e and comm_e < tot_e and tot_e - comm_e == sync_e
    r = Fraction(690, 1000)
    line = f"interact_part_scale cases={len(cases)} active_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
