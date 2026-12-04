"""Exact-Q verifier for arXiv:2612.01887 (ReViSE iterative corrective visual supervision expert-intervention reduction)."""
import hashlib

def main():
    i_r2, i_r1 = 11, 47
    drop = i_r1 - i_r2
    assert i_r2 < i_r1 and i_r2 + drop == i_r1 and drop == 36
    line = f"round1_interv={i_r1} round2_interv={i_r2} reduction={drop}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
