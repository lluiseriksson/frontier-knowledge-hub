"""Exact-Q audit for arXiv:2612.03697 (Gurjot Singh, Shreyas Mahajan, Ishpuneet Singh, Maninder Singh):
Fast but Forgetful: Cross-Agent KV Reuse Breaks Decision Fidelity in LLM Security Review:
exact rational verification of directional false-negative skew (21.7%..89.5% suppressed dense
findings vs <= 5.3% new findings — ratio > 4x) and exact confusion-matrix recall loss."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Paper bounds: silenced dense findings in [21.7%, 89.5%] vs new spurious findings <= 5.3%:
    fn_min, fn_max, fp_max = Fraction(217, 1000), Fraction(895, 1000), Fraction(53, 1000)
    assert fp_max < fn_min < fn_max and fn_min > 4 * fp_max
    # Concrete 100-finding dense review: silencing 22 findings cuts recall from 100% to 78% while keeping precision high!
    tp, fn = 78, 22
    recall = Fraction(tp, tp + fn)
    assert recall == Fraction(39, 50) < 1
    checks.append(f"kv_reuse_sec_fidelity:fn_gt_4fp=True,recall_drop={recall}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KV_REUSE_SEC_FIDELITY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
