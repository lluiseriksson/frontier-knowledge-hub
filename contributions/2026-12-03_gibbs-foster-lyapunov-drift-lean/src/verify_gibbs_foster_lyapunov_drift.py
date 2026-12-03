"""Exact-Q verifier for Foster-Lyapunov geometric drift contraction & invariant stationary envelope (arXiv:2612.02663)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Foster-Lyapunov drift recursion V_{n+1} = gamma * V_n + K (0 <= gamma < 1, K >= 0):
    # Closed form: V_n = gamma^n * V_0 + K * (1 - gamma^n) / (1 - gamma), converging geometrically to K / (1 - gamma)!
    gamma = Fraction(3, 5)
    K = Fraction(2)
    V0 = Fraction(20)
    V_star = K / (1 - gamma)  # 2 / (2/5) = 5

    V = V0
    drift_ok = True
    for n in range(10):
        closed = (gamma ** n) * V0 + K * (1 - gamma ** n) / (1 - gamma)
        # Exact distance contraction |V_n - V_star| = gamma^n * |V_0 - V_star|
        dist = V - V_star
        if V != closed or dist != (gamma ** n) * (V0 - V_star):
            drift_ok = False
        V = gamma * V + K
    ok &= drift_ok
    lines.append(f"foster_lyapunov_drift_10steps: gamma={gamma} V*={V_star} exact_geometric_contraction={drift_ok}")

    # 2. Sub-stationary start (V0 = 1 < V* = 5) stays monotonically bounded above by V* = 5 forever!
    V_lo = Fraction(1)
    lo_ok = True
    for _ in range(10):
        V_next = gamma * V_lo + K
        if not (V_lo < V_next < V_star):
            lo_ok = False
        V_lo = V_next
    ok &= lo_ok
    lines.append(f"sub_stationary_monotone_envelope_lt_Vstar={lo_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
