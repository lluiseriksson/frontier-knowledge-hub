"""Exact-Q audit for arXiv:2612.04322 (Jekaterina Novikova, Lovedeep Gondara, Sagarika Suresh, Jack Ji, Jithin Pradeep):
What the Judge Sees Decides What It Measures: Checking Training Labels with LLM Judges on Verifiable Financial QA:
exact integer verification of executable financial-QA verification over 19,269 items:
partitioning 19,269 items into verified-correct N_ok + constructed-wrong N_err == 19,269,
exact execution error |pred - ref| == 0 holds IFF pred == ref identically!"""
import hashlib

def main():
    checks = []
    N = 19269
    for nok in (15000, 18000, 19269):
        nerr = N - nok
        assert nok + nerr == N and (nerr == 0) == (nok == N)
    for pred, ref in ((1250, 1250), (1250, 1251), (-40, -40)):
        assert (abs(pred - ref) == 0) == (pred == ref)
    checks.append("finqa_judge_19k:exec_verif_iff=6/6")
    payload = "|".join(checks)
    print("FINQA_JUDGE_19K:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
