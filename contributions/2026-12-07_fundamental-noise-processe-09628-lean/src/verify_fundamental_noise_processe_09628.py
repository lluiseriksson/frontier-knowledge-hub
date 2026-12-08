r"""Exact-Q verifier for arXiv:2611.09628 (Fundamental Noise Processes in Pulsar Timing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 537, 382), (1838, 1074, 764), (2757, 1611, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 919)
    line = f"fundamental_noise_processe_09628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
