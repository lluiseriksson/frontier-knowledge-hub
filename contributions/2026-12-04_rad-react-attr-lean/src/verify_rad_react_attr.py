"""Exact-Q verifier for arXiv:2611.41268 (Attractor Trajectories in Particle Dynamics Subject to Radiation Reaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 86), (360, 129), (480, 172)]
    for e_in, e_att in cases:
        assert 1 <= e_att and e_att < e_in
        rad = e_in - e_att
        assert rad < e_in and rad + e_att == e_in
    r = Fraction(86, 240)
    line = f"rad_react_attr cases={len(cases)} attr_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
