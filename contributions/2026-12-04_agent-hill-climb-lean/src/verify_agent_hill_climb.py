"""Exact-Q verifier for arXiv:2612.05579 (Agentic hill climbing test-time policy optimization monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    # Accept-if-improved hill climbing step: v_next = max(v_curr, v_cand) >= v_curr
    traj = [42, 40, 55, 51, 68, 72]
    cur = traj[0]
    hist = [cur]
    for cand in traj[1:]:
        cur = max(cur, cand)
        hist.append(cur)
    assert all(hist[i] <= hist[i + 1] for i in range(len(hist) - 1)) and hist[-1] == 72
    r = Fraction(hist[-1] - hist[0], hist[0])
    line = f"agent_hill_climb steps={len(traj)} rel_gain={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
