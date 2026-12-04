"""Exact-Q verifier for arXiv:2612.03209 (AUC-CoT uncertainty-conditioned CoT inference savings)."""
import hashlib

def main():
    steps, triggered, c_base, c_cot = 100, 22, 10, 60
    always_cot = steps * (c_base + c_cot)
    auc_cot = steps * c_base + triggered * c_cot
    saved = always_cot - auc_cot
    assert saved == (steps - triggered) * c_cot == 4680
    line = f"always={always_cot} auc={auc_cot} saved={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
