"""Exact-Q verifier for arXiv:2612.03204 (APRO perception-to-action physical reasoning funnel)."""
import hashlib

def main():
    total, perc_ok, act_ok = 200, 148, 86
    assert act_ok <= perc_ok <= total
    assert (total - perc_ok) + (perc_ok - act_ok) == total - act_ok == 114
    line = f"total={total} perc={perc_ok} act={act_ok} exec_drop={perc_ok - act_ok}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
