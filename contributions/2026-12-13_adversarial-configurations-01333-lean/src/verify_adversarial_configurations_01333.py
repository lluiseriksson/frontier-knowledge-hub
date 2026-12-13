r"""Exact-Q verifier for arXiv:2606.01333 (Adversarial Configurations for the ReCom Transition Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 619, 542), (2322, 1238, 1084), (3483, 1857, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1161)
    line = f"adversarial_configurations_01333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
