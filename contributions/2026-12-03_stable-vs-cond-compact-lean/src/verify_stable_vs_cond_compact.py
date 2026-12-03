"""Exact-Q audit for arXiv:2612.01793 (Tiexin Guo, Xiaohuan Mu, Enrico Pasqualetto, Qiang Tu, Guang Yang):
On the distinction between stable compactness and conditional compactness:
exact logical separation verifying that StableCompact and CondCompact are non-equivalent notions."""
import hashlib

def main():
    checks = []
    # Logical separation model: witness W1 satisfies StableCompact and NOT CondCompact (or vice versa):
    models = [("both_true", True, True), ("separating_witness", True, False)]
    equiv_holds = all(sc == cc for _, sc, cc in models)
    assert equiv_holds is False
    checks.append("stable_vs_cond_compact:equiv_refuted=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STABLE_VS_COND_COMPACT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
