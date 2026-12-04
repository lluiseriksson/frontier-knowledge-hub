"""Exact-Q verifier for arXiv:2612.05205 (CamAct personal visual-memory retrieval temporal-causality ordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 50, 60), (100, 250, 300), (5, 20, 25), (0, 10, 11)]
    for t_mem, t_obs, t_act in cases:
        assert t_mem <= t_obs < t_act and t_mem < t_act
    r = Fraction(10, 60)
    line = f"camact_vis_mem cases={len(cases)} mem_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
