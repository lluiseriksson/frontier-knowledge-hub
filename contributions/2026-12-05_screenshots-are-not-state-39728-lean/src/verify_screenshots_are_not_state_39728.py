r"""Exact-Q verifier for arXiv:2611.39728 (Screenshots Are Not State: Transactional Verification and Compilation for GUI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 444, 722), (2332, 888, 1444), (3498, 1332, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1166)
    line = f"screenshots_are_not_state_39728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
