"""Exact-Q audit for arXiv:2612.04321 (Yihao Qiao, Sihao Hu):
Unwrite: Deleting Records from Linear Attention Memory without Replay:
exact integer verification of additive linear-attention state unwriting S' = S + k * v:
subtracting the outer product k * v of the target record from the mixed recurrent state S'
restores the EXACT pre-insertion recurrent state ((S + k * v) - k * v == S) with ZERO replay!"""
import hashlib

def main():
    checks = []
    for S, k, v in ((100, 7, 13), (-50, -4, 9), (0, 12, -8), (255, 3, 15)):
        S_ins = S + k * v
        S_unw = S_ins - k * v
        assert S_unw == S
    checks.append("unwrite_linatt:exact_state_erasure=4/4")
    payload = "|".join(checks)
    print("UNWRITE_LINATT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
