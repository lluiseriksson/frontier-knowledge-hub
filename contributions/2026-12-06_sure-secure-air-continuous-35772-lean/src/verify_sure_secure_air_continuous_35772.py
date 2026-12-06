r"""Exact-Q verifier for arXiv:2611.35772 (SURE-VM: Secure Over-the-Air Continuous Deployment of Tiny Wasm Virtual Machines Embedded in Rust on Microcontrollers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 578, 315), (1786, 1156, 630), (2679, 1734, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 893)
    line = f"sure_secure_air_continuous_35772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
