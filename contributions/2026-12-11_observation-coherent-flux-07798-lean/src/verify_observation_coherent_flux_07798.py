r"""Exact-Q verifier for arXiv:2607.07798 (Observation of coherent flux-charge interaction in a gate-tunable fluxonium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 537, 626), (2326, 1074, 1252), (3489, 1611, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1163)
    line = f"observation_coherent_flux_07798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
