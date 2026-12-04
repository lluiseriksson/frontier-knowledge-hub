"""Exact-Q verifier for arXiv:2612.04190 (Open-set Bengali writer verification threshold trade-off)."""
import hashlib

def main():
    imp_scores = [20, 35, 50, 62, 71]
    gen_scores = [58, 66, 78, 84, 92]
    far = lambda t: sum(1 for s in imp_scores if s >= t)
    frr = lambda t: sum(1 for s in gen_scores if s < t)
    for t1, t2 in [(40, 60), (60, 75), (75, 85)]:
        assert far(t2) <= far(t1) and frr(t1) <= frr(t2)
    line = f"FAR(60)={far(60)} FRR(60)={frr(60)} FAR(75)={far(75)} FRR(75)={frr(75)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
