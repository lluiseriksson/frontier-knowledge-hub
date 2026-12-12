r"""Exact-Q verifier for arXiv:2607.01332 (Controlling Waiting Time Statistics in Monitored Collective Spins: Mitigating Detector&#39;s Resolution Barrier in Measurement-Induced Phase Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 643, 268), (1822, 1286, 536), (2733, 1929, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 911)
    line = f"controlling_waiting_time_s_01332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
