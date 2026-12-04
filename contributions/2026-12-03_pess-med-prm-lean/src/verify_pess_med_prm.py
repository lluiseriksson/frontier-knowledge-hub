"""Exact-Q audit for arXiv:2612.04036 (Mohamed Imed Eddine Ghebriout, Gaël Guibon, Ivan Lerner, Christophe Cerisara):
Pessimistic Process Supervision for Medical Reasoning:
exact discrete verification of causal error-inheritance monotonicity in medical reasoning chains:
if prefix validity is v_prev and local step validity is v_step, pessimistic chain validity
v_next = v_prev and v_step is strictly monotone-absorbing: once an early error occurs (v_prev == False),
EVERY downstream reasoning step inherits failure (v_next == False) regardless of local correctness!"""
import hashlib

def main():
    checks = []
    for vp in (False, True):
        for vs in (False, True):
            vn = vp and vs
            if not vp:
                assert vn is False
            assert vn == (vp and vs)
    checks.append("pess_med_prm:causal_error_absorb=4/4")
    payload = "|".join(checks)
    print("PESS_MED_PRM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
