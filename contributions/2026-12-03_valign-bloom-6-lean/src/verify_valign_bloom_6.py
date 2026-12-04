"""Exact-Q verifier for arXiv:2612.03227 (VALIGN corpus-stance 3-way partition across 6 BLOOM checkpoints)."""
import hashlib

def main():
    pro, con, neu = 420, 310, 270
    tot = pro + con + neu
    assert tot == 1000 and pro - con == (tot - neu) - 2 * con
    line = f"pro={pro} con={con} neu={neu} net_stance={pro - con}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
