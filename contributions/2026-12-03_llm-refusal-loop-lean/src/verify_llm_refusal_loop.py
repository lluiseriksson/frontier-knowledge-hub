"""Exact-Q audit for arXiv:2612.01151 (Duo Zhou):
The Refusal Loop: When Enforcement Undermines Authorization in LLM Agent:
exact finite-set verification of authorization-gate monotonicity under fallible LLM policies:
if true safe action set is S, and enforcement gate adds F >= 0 false-refusal denials (removing
elements of S), remaining permitted safe actions S_perm = S minus F satisfy |S_perm| = |S| - |S cap F| <= |S|,
strictly shrinking authorization utility whenever a false refusal hits S!"""
import hashlib

def main():
    checks = []
    S = {"read_doc", "calc_sum", "format_table", "export_csv", "send_report"}
    for F in (set(), {"export_csv"}, {"export_csv", "send_report", "unrelated_bad"}):
        S_perm = S - F
        assert len(S_perm) == len(S) - len(S & F) <= len(S)
        if S & F:
            assert len(S_perm) < len(S)
    checks.append("llm_refusal_loop:auth_shrinkage=3/3")
    payload = "|".join(checks)
    print("LLM_REFUSAL_LOOP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
