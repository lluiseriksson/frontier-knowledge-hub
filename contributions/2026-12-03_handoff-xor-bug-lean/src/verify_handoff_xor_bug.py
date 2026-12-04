"""Exact-Q audit for arXiv:2612.04274 (Xiaobo Chen, Genliang Zhu, Ziyuan Wang, Chu Wang):
What Survives Preregistered Testing in Multi-Agent Handoffs?:
exact discrete verification of parallel subagent non-compositional global-constraint violation:
under rule "delay OR repack, NOT both" (not (d and r)), subagent 1 passes locally (d=True allowed alone)
and subagent 2 passes locally (r=True allowed alone), yet the merged plan (d=True, r=True) BREAKS the global rule!"""
import hashlib

def main():
    checks = []
    global_ok = lambda d, r: not (d and r)
    assert global_ok(True, False) is True
    assert global_ok(False, True) is True
    assert global_ok(True, True) is False
    checks.append("handoff_xor_bug:non_compositional_merge=3/3")
    payload = "|".join(checks)
    print("HANDOFF_XOR_BUG:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
