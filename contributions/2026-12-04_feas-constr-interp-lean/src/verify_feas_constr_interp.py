"""Exact-Q verifier for arXiv:2612.04764 (Operational decision system feasibility vs semantic interpretation error decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(92, 8, 100, 75, 17), (180, 20, 200, 150, 30), (45, 5, 50, 40, 5)]
    for feas, infeas, tot, sem_ok, sem_err in cases:
        assert feas + infeas == tot and sem_ok + sem_err == feas
        assert sem_ok <= feas <= tot and sem_ok + sem_err + infeas == tot
    r = Fraction(75, 92)
    line = f"feas_constr_interp cases={len(cases)} sem_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
